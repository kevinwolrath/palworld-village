-- REQ-A02 loader probe. It only writes to UE4SS.log; it changes no game state.
local TAG = "[WedgeVillagePoc]"

local major, minor, hotfix = UE4SS.GetVersion()
print(string.format("%s loaded v0.1.0 (UE4SS %d.%d.%d)\n", TAG, major, minor, hotfix))

RegisterInitGameStatePostHook(function()
    print(string.format("%s game state initialised\n", TAG))
end)
