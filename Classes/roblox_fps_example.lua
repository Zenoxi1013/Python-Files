-- Roblox FPS example: create a Tool with a LocalScript and a RemoteEvent in ReplicatedStorage.
-- Place the LocalScript under the Tool, and add a RemoteEvent named FiredEvent to ReplicatedStorage.

--[[
LocalScript (put this inside a Tool named "FPSGun")
Structure:
Tool
  - Handle
  - LocalScript (this code)

ReplicatedStorage
  - RemoteEvent named FiredEvent
]]

local tool = script.Parent
local players = game:GetService("Players")
local replicatedStorage = game:GetService("ReplicatedStorage")
local userInputService = game:GetService("UserInputService")
local runService = game:GetService("RunService")
local camera = workspace.CurrentCamera

local player = players.LocalPlayer
local mouse = player:GetMouse()
local equipped = false
local canFire = true
local fireRate = 0.18
local bulletRange = 300
local bulletDamage = 25

local firedEvent = replicatedStorage:WaitForChild("FiredEvent")

local function createCrosshair()
    local screenGui = Instance.new("ScreenGui")
    screenGui.Name = "FPSCrosshair"
    screenGui.ResetOnSpawn = false
    screenGui.Parent = player:WaitForChild("PlayerGui")

    local cross = Instance.new("Frame")
    cross.Name = "Crosshair"
    cross.Size = UDim2.new(0, 4, 0, 4)
    cross.Position = UDim2.new(0.5, -2, 0.5, -2)
    cross.BackgroundColor3 = Color3.fromRGB(120, 250, 255)
    cross.BorderSizePixel = 0
    cross.Parent = screenGui

    return screenGui
end

local crosshairGui = createCrosshair()

local function setFirstPerson()
    camera.CameraType = Enum.CameraType.Custom
    player.CameraMode = Enum.CameraMode.LockFirstPerson
end

local function makeMuzzleFlash(position)
    local flash = Instance.new("Part")
    flash.Size = Vector3.new(0.2, 0.2, 0.2)
    flash.Anchored = true
    flash.CanCollide = false
    flash.Material = Enum.Material.Neon
    flash.BrickColor = BrickColor.new("Bright yellow")
    flash.CFrame = CFrame.new(position)
    flash.Parent = workspace
    game:GetService("Debris"):AddItem(flash, 0.08)
end

local function fireBullet()
    if not canFire or not equipped then
        return
    end
    canFire = false

    local origin = camera.CFrame.Position
    local direction = (mouse.Hit.Position - origin).Unit * bulletRange

    local params = RaycastParams.new()
    params.FilterDescendantsInstances = {player.Character, tool}
    params.FilterType = Enum.RaycastFilterType.Blacklist
    params.IgnoreWater = true

    local result = workspace:Raycast(origin, direction, params)
    if result then
        makeMuzzleFlash(result.Position)
        local hitPart = result.Instance
        local hitModel = hitPart:FindFirstAncestorOfClass("Model")
        if hitModel then
            local humanoid = hitModel:FindFirstChildOfClass("Humanoid")
            if humanoid and humanoid.Health > 0 then
                firedEvent:FireServer(humanoid, bulletDamage)
            end
        end
    else
        makeMuzzleFlash(origin + direction)
    end

    wait(fireRate)
    canFire = true
end

local function onActivated()
    fireBullet()
end

local function onEquipped()
    equipped = true
    setFirstPerson()
    camera.FieldOfView = 70
end

local function onUnequipped()
    equipped = false
    camera.FieldOfView = 70
end

tool.Activated:Connect(onActivated)
tool.Equipped:Connect(onEquipped)
tool.Unequipped:Connect(onUnequipped)

-- Optional aim down sights using right mouse button
userInputService.InputBegan:Connect(function(input)
    if input.UserInputType == Enum.UserInputType.MouseButton2 and equipped then
        camera.FieldOfView = 35
    end
end)

userInputService.InputEnded:Connect(function(input)
    if input.UserInputType == Enum.UserInputType.MouseButton2 and equipped then
        camera.FieldOfView = 70
    end
end)


--[[
Server Script (place in ServerScriptService):
local replicatedStorage = game:GetService("ReplicatedStorage")
local firedEvent = Instance.new("RemoteEvent")
firedEvent.Name = "FiredEvent"
firedEvent.Parent = replicatedStorage

firedEvent.OnServerEvent:Connect(function(player, targetHumanoid, damage)
    if targetHumanoid and targetHumanoid.Health > 0 then
        local targetCharacter = targetHumanoid.Parent
        if targetCharacter and targetCharacter:FindFirstChild("HumanoidRootPart") then
            if targetCharacter ~= player.Character then
                targetHumanoid:TakeDamage(damage)
            end
        end
    end
end)
]]
