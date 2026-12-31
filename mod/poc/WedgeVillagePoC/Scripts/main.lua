-- WedgeVillage proof of concept (issue #2). Single-player test worlds only.
local TAG = "[WedgeVillagePoC] "
local SHOP_TABLE = "WedgeGeneralStore"
local WALL = { X = -346040, Y = 263411, Z = 4206 }
local LOAD_RADIUS = 15000 -- cm; the wall exists only while the player is this close

print(TAG .. "loaded marker=WEDGE-POC-7F3A\n")

-- The wall is never saved. It is recreated from this file, so removing the mod removes it.
local wall
local function update_wall()
  local player = FindFirstOf("PalPlayerCharacter")
  if not player:IsValid() then wall = nil; return end
  local p = player:K2_GetActorLocation()
  local near = (p.X - WALL.X) ^ 2 + (p.Y - WALL.Y) ^ 2 < LOAD_RADIUS ^ 2
  local exists = wall and wall:IsValid()
  if near and not exists then
    wall = player:GetWorld():SpawnActor(StaticFindObject("/Script/Engine.StaticMeshActor"), WALL, { Pitch = 0, Yaw = 0, Roll = 0 })
    wall:SetMobility(2) -- Movable
    wall.StaticMeshComponent:SetStaticMesh(StaticFindObject("/Engine/BasicShapes/Cube.Cube"))
    wall:SetActorScale3D({ X = 4, Y = 0.4, Z = 4 })
    print(TAG .. "wall created\n")
  elseif exists and not near then
    wall:K2_DestroyActor()
    wall = nil
    print(TAG .. "wall removed\n")
  end
end

-- PalSchema adds our shop table but does not attach it to the NPC, who would open a vanilla shop instead.
-- Once the merchant's data is ready, point the vendor component at our table and let the game rebuild the shop.
local function link_shop()
  for _, vendor in ipairs(FindAllOf("PalVenderDataComponent") or {}) do
    local owner = vendor:GetOwner()
    if owner:IsValid() and vendor:IsValidItemShop() and vendor.itemShopSimpleLotteryTableName.Key:ToString() ~= SHOP_TABLE then
      local parameter = owner.CharacterParameterComponent:GetIndividualParameter()
      if parameter:IsValid() and parameter:GetCharacterID():ToString() == "WedgeMerchant" then
        vendor.itemShopSimpleLotteryTableName.Key = FName(SHOP_TABLE)
        vendor:SetupShopData()
        print(TAG .. "merchant uses shop table " .. SHOP_TABLE .. "\n")
      end
    end
  end
end

LoopInGameThreadWithDelay(2000, function()
  update_wall()
  link_shop()
end)
