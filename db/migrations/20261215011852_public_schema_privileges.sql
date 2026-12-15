-- migrate:up
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO app_runtime;

-- migrate:down
REVOKE USAGE ON SCHEMA public FROM app_runtime;
GRANT USAGE ON SCHEMA public TO PUBLIC;
