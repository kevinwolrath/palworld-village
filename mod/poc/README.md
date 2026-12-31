# Loader probe (REQ-A02)

`WedgeVillagePoc` is an original UE4SS Lua mod that only writes lines to `UE4SS.log`.
**Status: not tested in Palworld.** Only the offline checks in `tests/test_poc.py` have run.

UE4SS must already be installed. The candidate build is `Okaetsu/RE-UE4SS`, tag
`palworld-4.0.0`; its compatibility with the installed game is unverified.
Back up saves and use a disposable world. Close the game before installing or removing.

From the repository root on the Windows PC (add `--game DIR` if Steam detection fails):

```sh
python tools/poc.py inventory
python tools/poc.py install
# start the game, load the disposable world, exit
python tools/poc.py check-log
python tools/poc.py uninstall
# start the game and load the world again, exit
python tools/poc.py check-log
```

Expected: the first `check-log` prints `[WedgeVillagePoc]` lines; the last prints
`no probe lines in UE4SS.log`. Confirm the log's timestamps are from the latest run.

Install adds one folder, `Mods/WedgeVillagePoc`, under UE4SS. It does not edit `mods.txt`,
saves or game files. Uninstall stops if that folder holds files it does not recognise.
