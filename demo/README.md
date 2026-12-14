# Replaying tox-min-req’s platform tests

[Commitkin](https://www.commitkin.com) runs downstream tests against a library PR so maintainers can see the effect before merging. This independent replay uses [packaging #1250](https://github.com/pypa/packaging/pull/1250) and [tox-min-req #21](https://github.com/Czaki/tox-min-req/pull/21). It reconstructs a focused test environment. The historical CI logs were unavailable.

The producer [demo](https://github.com/commitkin/demo-packaging-markers) snapshots packaging 4c663c9ef5e1ec4f64b01ea9a61c981890a56407 as 145da78631287efbd0ce84f410c427d618325a3b and cf100d20e09c270cb6e19e72edbd0d40728de501 as 3f626cac574ed1d8db2f33a744c96e2138701248, excluding .github. Both report 26.3.dev0. Build setup fixes file timestamps to the upstream change time for repeatable wheels.

The consumer uses [48b2dcc](https://github.com/Czaki/tox-min-req/tree/48b2dcc99a8bf6d382f91b7322555831c192fd41). The tests, data and parser are unchanged. The root conftest reports imports after the run. We generated _version.py with setuptools-scm 10.3.4 in that checkout, replaced .github automation, kept the original project manifest as demo/upstream.toml and pinned just the required wheels in requirements.txt. This runs the parser straight from source without installing tox or invoking its plugin.

```
python -m pytest --disable-plugin-autoload -vv tests/test_parsing_files.py
```

The tests switch sys.platform inside a Linux process. Both files require pandas >=0.25.0 for win32. The expected result is a dictionary of minimum versions. This tests neither Windows itself nor an installation.
