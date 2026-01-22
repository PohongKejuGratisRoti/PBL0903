from fastapi import FastAPI, Request, HTTPException 
from fastapi.middleware.cors import CORSMiddleware
#konverrsi path ke base dir
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
# naik satu level, ribet  karena python dibuat sama monyet
DB1 = BASE_DIR.parent / "databases" / "carsweb1.db"
DB2 = BASE_DIR.parent / "databases" / "carsweb2.db"
app = FastAPI()
def sync_write(func, *args):
    r1 = func(DB1, *args)
    r2 = func(DB2, *args)

    if r1 == -1 or r2 == -1:
        return -1

    if r1 != r2:
        # IDs should match if schema is identical
        return -2

    return r1


def sync_update(func, *args):
    r1 = func(DB1, *args)
    r2 = func(DB2, *args)

    if r1 == -1 or r2 == -1:
        return -1

    if r1 == 0 or r2 == 0:
        return 0

    return 1


def sync_delete(func, *args):
    r1 = func(DB1, *args)
    r2 = func(DB2, *args)

    if r1 == -1 or r2 == -1:
        return -1

    if r1 == 0 or r2 == 0:
        return 0

    return 1
