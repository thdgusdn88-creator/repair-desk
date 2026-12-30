# =====================================================
# 수리 조회 API · routers/repairs.py  (3~4단계)
# 할 일: /repairs로 시작하는 주소들과 접수 데이터
# =====================================================

# ---------- import ----------
from fastapi import APIRouter, HTTPException
from models.repair import Bill, Device, Repair, RepairOut, RepairStatus


# ---------- router ----------
# prefix를 정해 두면 아래 주소에서 "/repairs"를 생략할 수 있어요
router = APIRouter(prefix="/repairs")


# ---------- 접수 데이터 (과제에서 주어진 코드, 그대로 사용) ----------
repairs = [
    Repair(id=1, customer="김하늘", contact="010-0000-0001", device=Device.phone,
           symptom="화면이 깨졌어요", status=RepairStatus.done, part_price=80000),
    Repair(id=2, customer="이바다", contact="010-0000-0002", device=Device.laptop,
           symptom="전원이 안 켜져요", status=RepairStatus.repairing, part_price=120000),
    Repair(id=3, customer="박나무", contact="010-0000-0003", device=Device.tablet,
           symptom="충전이 안 돼요", status=RepairStatus.received, part_price=0),
    Repair(id=4, customer="최구름", contact="010-0000-0004", device=Device.laptop,
           symptom="키보드가 안 눌려요", status=RepairStatus.done, part_price=45000),
    Repair(id=5, customer="정별", contact="010-0000-0005", device=Device.phone,
           symptom="배터리가 빨리 닳아요", status=RepairStatus.received, part_price=0),
]


# ---------- 한 건 찾기 (3단계·4단계에서 같이 씀) ----------
def find_repair(repair_id: int) -> Repair:
    for repair in repairs:
        if repair.id == repair_id:
            return repair
    raise HTTPException(status_code=404, detail=f"{repair_id}번 접수가 없어요")


# =====================================================
# 3단계 — 목록과 한 건 조회
# =====================================================

# ---------- GET /repairs : 접수 전체 ----------
# -> list[RepairOut] 덕분에 contact, part_price는 응답에서 빠져요
@router.get("")
def get_repairs() -> list[RepairOut]:
    return repairs


# ---------- GET /repairs/{repair_id} : 한 건 ----------
# 주소의 "2"는 repair_id: int 덕분에 숫자 2로 바뀌어요. "abc"를 넣으면 422
@router.get("/{repair_id}")
def get_repair(repair_id: int) -> RepairOut:
    return find_repair(repair_id)

# 확인 (3단계): uv run check.py → 10개 중 4개 통과


# =====================================================
# 4단계 — 상태로 고르기, 수리비 계산
# =====================================================

# ---------- GET /repairs/status/{status} ----------
# status: RepairStatus라서 없는 상태(broken 등)는 FastAPI가 알아서 422를 줘요
@router.get("/status/{status}")
def get_repairs_by_status(status: RepairStatus) -> list[RepairOut]:
    return [repair for repair in repairs if repair.status == status]


# ---------- 작업비 표 ----------
LABOR = {
    Device.phone: 20000,
    Device.laptop: 30000,
    Device.tablet: 25000,
}


# ---------- GET /repairs/{repair_id}/bill ----------
@router.get("/{repair_id}/bill")
def get_bill(repair_id: int) -> Bill:
    repair = find_repair(repair_id)                 # 1. 없으면 404
    if repair.status != RepairStatus.done:          # 2. 안 끝났으면 400
        raise HTTPException(status_code=400, detail="아직 수리가 끝나지 않았어요")
    labor = LABOR[repair.device]                    # 3. 작업비 꺼내기
    total = repair.part_price + labor               # 4. 합계
    return Bill(id=repair.id, device=repair.device, total=total)  # 5.

# 확인 (4단계): uv run check.py → 10개 중 10개 통과 🎉