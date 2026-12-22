CREATE TABLE bookings (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    actor text NOT NULL,
    slot text NOT NULL UNIQUE CHECK (slot = 'tue-1800')
);

CREATE TABLE booking_requests (
    actor text NOT NULL,
    request_key text NOT NULL,
    slot text NOT NULL,
    confirmed_id bigint REFERENCES bookings(id),
    PRIMARY KEY (actor, request_key)
);

-- Call as one statement at READ COMMITTED. Commit before sending the reply.
CREATE FUNCTION reserve(p_actor text, p_key text, p_slot text)
RETURNS TABLE (http_status integer, result_code text, booking_id bigint)
LANGUAGE plpgsql AS $$
DECLARE
    new_id bigint;
    saved booking_requests%ROWTYPE;
BEGIN
    -- A concurrent retry waits here for the original transaction to finish.
    INSERT INTO booking_requests (actor, request_key, slot)
    VALUES (p_actor, p_key, p_slot)
    ON CONFLICT (actor, request_key) DO NOTHING;

    IF FOUND THEN
        -- Only a new command competes for the slot. The unique index decides.
        INSERT INTO bookings (actor, slot) VALUES (p_actor, p_slot)
        ON CONFLICT (slot) DO NOTHING
        RETURNING id INTO new_id;

        IF FOUND THEN
            UPDATE booking_requests SET confirmed_id = new_id
            WHERE actor = p_actor AND request_key = p_key;
        END IF;
    END IF;

    -- A separate statement sees the committed winner after any conflict wait.
    SELECT * INTO STRICT saved FROM booking_requests
    WHERE actor = p_actor AND request_key = p_key;

    IF saved.slot IS DISTINCT FROM p_slot THEN
        RETURN QUERY SELECT 422, 'KEY_REUSED'::text, NULL::bigint;
    ELSIF saved.confirmed_id IS NULL THEN
        -- In a committed record, a missing ID is a durable rejection.
        RETURN QUERY SELECT 409, 'SLOT_TAKEN'::text, NULL::bigint;
    ELSE
        RETURN QUERY SELECT 201, 'CONFIRMED'::text, saved.confirmed_id;
    END IF;
END;
$$;
