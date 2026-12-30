# =====================================================
# 수리 조회 API · models/repair.py  (2단계)
# 할 일: 주고받는 값의 "모양"을 정해요. Enum 2개 + Pydantic 모델 3개
# =====================================================

from enum import Enum
from pydantic import BaseModel


# ---------- Enum ① Device: 맡길 수 있는 기기 (이 셋 말고는 받지 않아요) ----------
class Device(str, Enum):
    phone = "phone"      # 휴대폰
    laptop = "laptop"    # 노트북
    tablet = "tablet"    # 태블릿


# ---------- Enum ② RepairStatus: 수리가 어디까지 됐는지 ----------
class RepairStatus(str, Enum):
    received = "received"      # 접수됨
    repairing = "repairing"    # 수리 중
    done = "done"              # 끝남


# ---------- 모델 ① Repair: 가게가 보관하는 접수 한 건 (응답으로 보내지 않아요) ----------
class Repair(BaseModel):
    id: int
    customer: str
    contact: str           # 가게만 봐요
    device: Device
    symptom: str
    status: RepairStatus
    part_price: int        # 가게만 봐요


# ---------- 모델 ② RepairOut: 손님에게 보여 주는 접수 한 건 ----------
# contact, part_price를 뺀 5칸 → 손님 연락처·가게 원가가 밖으로 새지 않아요
class RepairOut(BaseModel):
    id: int
    customer: str
    device: Device
    symptom: str
    status: RepairStatus


# ---------- 모델 ③ Bill: 손님이 낼 수리비 한 건 ----------
class Bill(BaseModel):
    id: int
    device: Device
    total: int             # 부품값 + 작업비


# ---------- (도전 1용) Summary: 상태별 건수 ----------
class Summary(BaseModel):
    received: int
    repairing: int
    done: int


# 확인 (2단계):
#   uv run python -c "from models.repair import *; print(Bill(id=1, device='phone', total=100000))"
#   → id=1 device=<Device.phone: 'phone'> total=100000
#   'phone'이라는 글자가 Device.phone으로 바뀌는 건, Pydantic이 칸의 타입(Device)에 맞춰 값을 바꿔 넣기 때문이에요