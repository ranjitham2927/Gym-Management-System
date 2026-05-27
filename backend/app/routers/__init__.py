from .members import router as members_router
from .packages import router as packages_router
from .payments import router as payments_router
from .staff import router as staff_router
from .staff_attendance import router as staff_attendance_router
from .leads import router as leads_router
from .enquiries import router as enquiries_router
from .appointments import router as appointments_router
from .finance import router as finance_router

__all__ = [
    "members_router",
    "packages_router",
    "payments_router",
    "staff_router",
    "staff_attendance_router",
    "leads_router",
    "enquiries_router",
    "appointments_router",
    "finance_router",
]
