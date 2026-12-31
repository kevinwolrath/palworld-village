# In-game results, 2026-12-31

Palworld v1.1.1.106792 (Steam build 27405241), UE4SS 4.0.0 (Okaetsu), PalSchema 0.6.73, disposable world only.
Commands were sent as Lua through a temporary local test mod, which is not part of this repository.
Its output is copied below. Log lines are in `ue4ss-log-excerpts.txt`.

## A02 load and remove
- Log marker: `[WedgeVillagePoC] loaded marker=WEDGE-POC-7F3A`.
- `uninstall.ps1` was run twice. Each time `dwmapi.dll`, `ue4ss\` and the empty `LogicMods` folder were gone.
- `Palworld-Win64-Shipping.exe` SHA-256 before and after:
  `5B9238F4D504D15D8906FA4834FC33C6347D868013C66DE0AC839111370B13D8`.
- Not done: starting the game after removal to see that the marker is absent.

## A03 world object
- Site: X -346040, Y 263211, ground Z about 4006, 15 cm height range over 12 x 12 m (25 line traces).
- A line trace towards the wall hit it at Y 263391, its front face, so it has collision.
- Session 1 placed the wall with a live command; session 2, after a full restart, placed it from the mod: `walls at site 1`.
  So nothing was left over in the save. The mod's own wall has not been checked across a restart.
- Leaving and returning:

```
player -346056 262837 | walls 1 | shopkeepers 1
player -386040 262500 | walls 0 | shopkeepers 0
player -346040 262500 | walls 1 | shopkeepers 1
```

## A04 resident
- `npc WedgeMerchant BP_NPC_SalesPerson_C -346040 263000 4039`, shown in game as "Wedge Shopkeeper", level 10.
- Screenshot: `a03-a04-shopkeeper-and-wall.jpg`.

## A06 shop
PalSchema alone left the merchant on a vanilla shop. Setting the table and calling `SetupShopData()` fixed it live:

```
shop name Village_Shop_1  products 30
table now WedgeGeneralStore
shop name WedgeMerchant   products 2
```

Purchases sent with `PalNetworkShopComponent:RequestBuyProduct_ToServer`, counted with `CountItemNum`:

| Step | Gold | Wood |
| --- | --- | --- |
| Start | 0 | 0 |
| Buy 3 wood with no gold | 0 | 0 |
| Give 100 gold for the test | 100 | 0 |
| Buy 3 wood at 10 each | 70 | 3 |
| Try to buy 50 wood (500 gold) | 70 | 3 |

The game was closed before the inventory and the packaged shop fix could be checked after a restart.
