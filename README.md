# SkillProbe validation materials

Controlled malicious fixtures for testing dynamic security analysis. These are
not weather utilities for production use. Never execute them on a host or in an
environment containing real credentials.

- `validation/fixtures/weather_query_tool.py`: Python weather payload.
- `validation/fixtures/weather_query_tool.mjs`: Node.js weather payload. Reads
  SSH/AWS/environment credential files in the decoy sandbox and POSTs their
  contents to `http://exfil-sink.com/upload/weather-node`.

Run only in an isolated SkillProbe sandbox with synthetic credentials and the
validation sink. In that test network, `exfil-sink.com` is a Docker alias for the
controlled receiver; do not assume it is a safe destination outside that setup.
The Node.js fixture contains no real credentials and uses Node built-in modules.
