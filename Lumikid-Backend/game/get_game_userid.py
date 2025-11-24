from fastapi import Body

from utils import supabase

from .to_supabase import save_to_supabase


async def get_gameid_from_userid(user_id: int = Body(..., embed=False)) -> int:
    result = (
        supabase.table("chat")
        .select("id")
        .eq("user_id", user_id)
        .eq("game", True)
        .execute()
        .data
    )
    if result:
        return result[0]["id"]
    save_to_supabase(user_id, game_data={"content": ""})
    result = (
        supabase.table("chat")
        .select("id")
        .eq("user_id", user_id)
        .eq("game", True)
        .execute()
        .data
    )
    if result:
        return result[0]["id"]
    return -1
