import asyncio
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from concurrent.futures import ThreadPoolExecutor

from gst_checker      import check_gst
from mca_checker      import check_mca
from bank_checker     import check_bank
from aadhaar_checker  import check_aadhaar
from behaviour_checker import check_behaviour
from address_checker  import check_address
from risk_engine      import get_verdict

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

app = FastAPI(title="SellerVerify API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

executor = ThreadPoolExecutor(max_workers=6)

class SellerRequest(BaseModel):
    business_name:      str
    gst_number:         Optional[str] = ""
    account_number:     Optional[str] = ""
    ifsc_code:          Optional[str] = ""
    aadhaar_number:     Optional[str] = ""
    pincode:            Optional[str] = ""
    address:            Optional[str] = ""
    business_description: Optional[str] = ""
    ip_address:         Optional[str] = "0.0.0.0"
    device_id:          Optional[str] = "unknown"
    phone_number:       Optional[str] = ""
    previous_accounts:  Optional[int] = 0

@app.get("/")
def root():
    return {"message": "SellerVerify API is running!", "version": "1.0"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/verify-seller")
async def verify_seller(req: SellerRequest):
    loop = asyncio.get_event_loop()

    # Instant checks — no network
    gst_result      = check_gst(req.gst_number)
    mca_result      = check_mca(req.business_name)
    aadhaar_result  = check_aadhaar(req.aadhaar_number)
    address_result  = check_address(req.pincode, req.address)
    behaviour_result = check_behaviour(
        req.ip_address, req.device_id,
        req.phone_number, req.business_description,
        req.previous_accounts
    )

    # Bank check — async
    bank_result = await loop.run_in_executor(
        executor, check_bank, req.account_number, req.ifsc_code
    )

    verdict = get_verdict(
        gst_result["score"],
        mca_result["score"],
        bank_result["score"],
        aadhaar_result["score"],
        behaviour_result["score"],
        address_result["score"]
    )

    return {
        "business_name": req.business_name,
        "checks": {
            "gst":       gst_result,
            "mca":       mca_result,
            "bank":      bank_result,
            "aadhaar":   aadhaar_result,
            "behaviour": behaviour_result,
            "address":   address_result,
        },
        "result": verdict
    }
