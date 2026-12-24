# envfile

Read and write a small subset of `.env` files.

Handles comments, `export `, empty values, and quotes around values that contain spaces. Does not expand variables and does not look at the process environment.

```python
from envfile import parse_env, emit_env, overlay_env, changed_keys, without_keys, shared_keys, only_left, only_right, blank_keys, filled_keys, key_count, blank_count, filled_count, shared_count, only_left_count, only_right_count, all_filled, all_blank, has_changes

data = parse_env("NAME=Ada\n")
print(emit_env(overlay_env(data, {"NAME": "Grace"})))
changed_keys({"NAME": "Ada"}, {"NAME": "Grace"})  # ["NAME"]
without_keys({"NAME": "Ada", "CITY": "North"}, ["CITY"])
```

```bash
python -m unittest test_envfile.py
```

MIT
