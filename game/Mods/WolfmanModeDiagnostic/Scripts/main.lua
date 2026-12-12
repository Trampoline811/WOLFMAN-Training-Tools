-- WOLFMAN Training Tools V1.0 - Offline Training gate (UE4SS Lua side).
-- Writes Mods\WOLFMANTrainingTools\Data\training_state.txt; the C++ mod enables its tools only while this file says
-- CANDIDATE (offline Training Mode, battle running, both players valid). Anything else keeps every tool LOCKED.
-- V1.0 public: the path is found from this script's own location instead of a fixed drive (logic unchanged).
local function state_path()
    local info = debug and debug.getinfo and debug.getinfo(1, "S")
    local src = (info and info.source) or ""
    src = src:gsub("^@", ""):gsub("\\", "/")
    local mods = src:match("^(.*)/[^/]+/[Ss]cripts/[^/]+$")
    if mods and mods ~= "" then
        return mods .. "/WOLFMANTrainingTools/Data/training_state.txt"
    end
    return "Mods/WOLFMANTrainingTools/Data/training_state.txt"   -- relative to the game's Win64 folder
end

local path = state_path()

local pending = false
local lastState = ""

local function valid(obj)
    return obj ~= nil and obj:IsValid()
end

local function readState()
    local subsystem = FindFirstOf("GamePlayGameInstanceSubsystem")

    if not valid(subsystem) then
        return "LOCKED|SUBSYSTEM_UNAVAILABLE"
    end

    if subsystem:GetGameMode() ~= 3 then
        return "LOCKED|NOT_TRAINING"
    end

    if subsystem:IsOnlineMode() ~= false then
        return "LOCKED|ONLINE"
    end

    if subsystem:GetMatchingFromTraining() ~= false then
        return "LOCKED|MATCHMAKING"
    end

    local battle = FindFirstOf("GameModeBattle")

    if not valid(battle) then
        return "LOCKED|NO_BATTLE"
    end

    if battle:IsBegan() ~= true then
        return "LOCKED|WAITING_BATTLE"
    end

    if battle:IsBattleFinished() ~= false then
        return "LOCKED|BATTLE_FINISHED"
    end

    if battle:IsRoundFinished() ~= false then
        return "LOCKED|ROUND_FINISHED"
    end

    local p1 = battle:GetPlayerCharacter(0)
    local p2 = battle:GetPlayerCharacter(1)

    if not valid(p1) or not valid(p2) then
        return "LOCKED|PLAYERS_UNAVAILABLE"
    end

    return "CANDIDATE|P1=" .. tostring(p1:GetCharID()) ..
           "|P2=" .. tostring(p2:GetCharID())
end

local function publish(state)
    local file = io.open(path, "w")

    if not file then
        print("[WOLFMAN V007] FILE ERROR\n")
        return
    end

    file:write(state .. "\n")
    file:close()

    if state ~= lastState then
        lastState = state
        print("[WOLFMAN V007] " .. state .. "\n")
    end
end

publish("LOCKED|INITIALIZING")

LoopAsync(500, function()
    if not pending then
        pending = true

        ExecuteInGameThread(function()
            local ok, state = pcall(readState)

            if not ok then
                state = "LOCKED|READ_ERROR"
            end

            pcall(publish, state)
            pending = false
        end)
    end

    return false
end)

print("[WOLFMAN V007] Training Gate Diagnostic loaded\n")
