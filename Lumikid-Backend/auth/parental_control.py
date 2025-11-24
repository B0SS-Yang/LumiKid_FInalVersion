from fastapi import HTTPException

from utils import supabase

from .schemas import ActivationStatus, ParentPasswordChange, ParentPasswordInput


async def set_parent_password(data: ParentPasswordInput):
    uid = data.uid
    password = data.pin

    result = supabase.table("User").select("*").eq("user_id", uid).execute()
    if not result.data or result.data[0]["activated"] != ActivationStatus.VERIFIED:
        raise HTTPException(
            status_code=400, detail="Account does not exist, or not verified"
        )

    if result.data[0].get("parent_password"):
        raise HTTPException(status_code=400, detail="Parent password is already set")

    supabase.table("User").update({"parent_password": password}).eq(
        "user_id", uid
    ).execute()

    return {"message": "Parent password set successfully", "status": "success"}


async def check_parent_password(data: ParentPasswordInput):
    uid = data.uid
    password = data.pin

    result = (
        supabase.table("User")
        .select("parent_password", "activated")
        .eq("user_id", uid)
        .execute()
    )
    if not result.data or result.data[0]["activated"] == ActivationStatus.DELETED:
        raise HTTPException(status_code=400, detail="Account does not exist")

    parent_password = result.data[0].get("parent_password")

    # Treat empty/missing password as incorrect
    if not parent_password or parent_password != password:
        return {"message": "Incorrect parent password", "status": "fail"}

    return {"message": "Parent password verified", "status": "success"}


async def reset_parent_password(data: ParentPasswordChange):
    userid = data.uid
    password = data.password

    # check if the password is correct
    result = supabase.table("User").select("*").eq("user_id", userid).execute().data
    if len(result) == 0:
        raise HTTPException(status_code=400, detail="Account does not exist")
    if result[0]["password"] != password:
        raise HTTPException(status_code=400, detail="Incorrect password")
    supabase.table("User").update({"parent_password": None}).eq(
        "user_id", userid
    ).execute()
    return {
        "message": "Parent password reset to None, pls set a new one",
        "status": "success",
    }
