from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import uuid
import os
from motor.motor_asyncio import AsyncIOMotorClient
import asyncio
from contextlib import asynccontextmanager
import json

# Database connection
MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DATABASE_NAME = "petcare_hub"

# Global database client
db_client = None
database = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    global db_client, database
    db_client = AsyncIOMotorClient(MONGO_URL)
    database = db_client[DATABASE_NAME]
    
    # Initialize sample data
    await initialize_sample_data()
    
    yield
    
    # Shutdown
    if db_client:
        db_client.close()

app = FastAPI(
    title="PetCare Hub API",
    description="Global Veterinary Management Platform",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Pydantic Models
class ClinicModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    address: str
    phone: str
    email: str
    country: str
    timezone: str
    specialties: List[str]
    created_at: datetime = Field(default_factory=datetime.utcnow)

class VeterinarianModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    specialization: str
    clinic_id: str
    license_number: str
    years_experience: int
    languages: List[str]
    created_at: datetime = Field(default_factory=datetime.utcnow)

class PetOwnerModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    phone: str
    address: str
    preferred_language: str = "en"
    emergency_contact: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class PetModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    species: str
    breed: str
    age: int
    weight: float
    color: str
    owner_id: str
    clinic_id: str
    microchip_id: Optional[str] = None
    allergies: List[str] = []
    medications: List[str] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AppointmentModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    pet_id: str
    veterinarian_id: str
    clinic_id: str
    appointment_date: datetime
    duration_minutes: int = 30
    reason: str
    status: str = "scheduled"  # scheduled, in_progress, completed, cancelled
    priority: str = "normal"  # low, normal, high, emergency
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class HealthRecordModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    pet_id: str
    veterinarian_id: str
    appointment_id: Optional[str] = None
    record_type: str  # checkup, vaccination, surgery, emergency, etc.
    diagnosis: str
    treatment: str
    medications_prescribed: List[str] = []
    follow_up_required: bool = False
    follow_up_date: Optional[datetime] = None
    attachments: List[str] = []  # file paths
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TaskModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    clinic_id: str
    veterinarian_id: str
    title: str
    description: str
    priority: str = "normal"
    status: str = "pending"  # pending, in_progress, completed
    due_date: Optional[datetime] = None
    pet_id: Optional[str] = None
    appointment_id: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AlertModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    clinic_id: str
    alert_type: str  # health_anomaly, appointment_reminder, emergency, system
    title: str
    message: str
    priority: str = "normal"
    is_read: bool = False
    pet_id: Optional[str] = None
    veterinarian_id: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Helper function to convert MongoDB documents
def convert_mongo_doc(doc):
    """Convert MongoDB document to JSON-serializable format"""
    if not doc:
        return None
    
    if isinstance(doc, list):
        return [convert_mongo_doc(item) for item in doc]
    
    if isinstance(doc, dict):
        converted = {}
        for key, value in doc.items():
            if key == "_id":
                # Skip MongoDB's _id field as we use our own id field
                continue
            elif hasattr(value, '__dict__'):
                # Convert Pydantic models or other objects with __dict__
                converted[key] = convert_mongo_doc(vars(value))
            elif isinstance(value, (list, dict)):
                converted[key] = convert_mongo_doc(value)
            else:
                converted[key] = value
        return converted
    
    return doc

# Authentication middleware (simplified for MVP)
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    # For MVP, we'll use a simple token validation
    # In production, implement proper JWT validation
    if credentials.credentials == "demo-token":
        return {"user_id": "demo-vet-1", "clinic_id": "clinic-1"}
    raise HTTPException(status_code=401, detail="Invalid token")

# Sample data initialization
async def initialize_sample_data():
    """Initialize comprehensive sample data for demonstration"""
    
    # Check if data already exists
    existing = await database.clinics.find_one()
    if existing:
        return
    
    # Sample Clinics
    clinics = [
        {
            "id": "clinic-1",
            "name": "Downtown Veterinary Clinic",
            "address": "123 Main St, Madrid, Spain",
            "phone": "+34 911 123 456",
            "email": "info@downtownvet.es",
            "country": "Spain",
            "timezone": "Europe/Madrid",
            "specialties": ["General Practice", "Surgery", "Dentistry"],
            "created_at": datetime.utcnow()
        },
        {
            "id": "clinic-2", 
            "name": "Pet Care International",
            "address": "456 Oak Ave, London, UK",
            "phone": "+44 20 7946 0958",
            "email": "contact@petcareintl.co.uk",
            "country": "United Kingdom",
            "timezone": "Europe/London",
            "specialties": ["Emergency Care", "Cardiology", "Oncology"],
            "created_at": datetime.utcnow()
        }
    ]
    
    # Sample Veterinarians
    veterinarians = [
        {
            "id": "vet-1",
            "name": "Dr. Maria Rodriguez",
            "email": "maria@downtownvet.es",
            "specialization": "General Practice",
            "clinic_id": "clinic-1",
            "license_number": "VET-ES-2019-001",
            "years_experience": 8,
            "languages": ["Spanish", "English", "Portuguese"],
            "created_at": datetime.utcnow()
        },
        {
            "id": "vet-2",
            "name": "Dr. James Wilson",
            "email": "james@petcareintl.co.uk",
            "specialization": "Surgery",
            "clinic_id": "clinic-2",
            "license_number": "VET-UK-2017-045",
            "years_experience": 12,
            "languages": ["English", "French"],
            "created_at": datetime.utcnow()
        }
    ]
    
    # Sample Pet Owners
    owners = [
        {
            "id": "owner-1",
            "name": "Carlos Mendez",
            "email": "carlos.mendez@email.com",
            "phone": "+34 600 123 456",
            "address": "Calle Gran Via 15, Madrid",
            "preferred_language": "es",
            "emergency_contact": "+34 600 987 654",
            "created_at": datetime.utcnow()
        },
        {
            "id": "owner-2",
            "name": "Sarah Johnson",
            "email": "sarah.johnson@email.com", 
            "phone": "+44 7700 900123",
            "address": "15 Baker Street, London",
            "preferred_language": "en",
            "emergency_contact": "+44 7700 900456",
            "created_at": datetime.utcnow()
        }
    ]
    
    # Sample Pets
    pets = [
        {
            "id": "pet-1",
            "name": "Luna",
            "species": "Dog",
            "breed": "Golden Retriever",
            "age": 3,
            "weight": 28.5,
            "color": "Golden",
            "owner_id": "owner-1",
            "clinic_id": "clinic-1",
            "microchip_id": "ESP-123456789",
            "allergies": ["Chicken"],
            "medications": [],
            "created_at": datetime.utcnow()
        },
        {
            "id": "pet-2",
            "name": "Whiskers",
            "species": "Cat",
            "breed": "British Shorthair",
            "age": 5,
            "weight": 4.2,
            "color": "Gray",
            "owner_id": "owner-2",
            "clinic_id": "clinic-2",
            "microchip_id": "UK-987654321",
            "allergies": [],
            "medications": ["Thyroid medication"],
            "created_at": datetime.utcnow()
        }
    ]
    
    # Sample Appointments
    today = datetime.utcnow()
    appointments = [
        {
            "id": "apt-1",
            "pet_id": "pet-1",
            "veterinarian_id": "vet-1",
            "clinic_id": "clinic-1",
            "appointment_date": today + timedelta(hours=2),
            "duration_minutes": 30,
            "reason": "Annual checkup and vaccinations",
            "status": "scheduled",
            "priority": "normal",
            "notes": "Healthy dog, routine visit",
            "created_at": datetime.utcnow()
        },
        {
            "id": "apt-2",
            "pet_id": "pet-2",
            "veterinarian_id": "vet-2",
            "clinic_id": "clinic-2",
            "appointment_date": today + timedelta(hours=4),
            "duration_minutes": 45,
            "reason": "Follow-up thyroid check",
            "status": "scheduled", 
            "priority": "high",
            "notes": "Monitor thyroid medication effectiveness",
            "created_at": datetime.utcnow()
        }
    ]
    
    # Sample Health Records
    health_records = [
        {
            "id": "record-1",
            "pet_id": "pet-1",
            "veterinarian_id": "vet-1",
            "record_type": "vaccination",
            "diagnosis": "Healthy - Routine vaccination",
            "treatment": "Rabies and DHPP vaccines administered",
            "medications_prescribed": [],
            "follow_up_required": True,
            "follow_up_date": today + timedelta(days=365),
            "attachments": [],
            "created_at": datetime.utcnow() - timedelta(days=30)
        }
    ]
    
    # Sample Tasks
    tasks = [
        {
            "id": "task-1",
            "clinic_id": "clinic-1",
            "veterinarian_id": "vet-1",
            "title": "Review Lab Results",
            "description": "Check blood work results for Luna",
            "priority": "high",
            "status": "pending",
            "due_date": today + timedelta(hours=1),
            "pet_id": "pet-1",
            "created_at": datetime.utcnow()
        },
        {
            "id": "task-2",
            "clinic_id": "clinic-1",
            "veterinarian_id": "vet-1",
            "title": "Update Inventory",
            "description": "Restock vaccination supplies",
            "priority": "normal",
            "status": "pending",
            "due_date": today + timedelta(days=1),
            "created_at": datetime.utcnow()
        }
    ]
    
    # Sample Alerts
    alerts = [
        {
            "id": "alert-1",
            "clinic_id": "clinic-1",
            "alert_type": "appointment_reminder",
            "title": "Upcoming Appointment",
            "message": "Luna's appointment in 2 hours",
            "priority": "normal",
            "is_read": False,
            "pet_id": "pet-1",
            "veterinarian_id": "vet-1",
            "created_at": datetime.utcnow()
        },
        {
            "id": "alert-2",
            "clinic_id": "clinic-2",
            "alert_type": "health_anomaly",
            "title": "Health Alert",
            "message": "Whiskers' weight has decreased by 15% since last visit",
            "priority": "high",
            "is_read": False,
            "pet_id": "pet-2",
            "veterinarian_id": "vet-2",
            "created_at": datetime.utcnow()
        }
    ]
    
    # Insert all sample data
    await database.clinics.insert_many(clinics)
    await database.veterinarians.insert_many(veterinarians)
    await database.pet_owners.insert_many(owners)
    await database.pets.insert_many(pets)
    await database.appointments.insert_many(appointments)
    await database.health_records.insert_many(health_records)
    await database.tasks.insert_many(tasks)
    await database.alerts.insert_many(alerts)
    
    print("✅ Sample data initialized successfully!")

# API Routes

@app.get("/")
async def root():
    return {"message": "PetCare Hub API - Transforming Global Veterinary Care", "version": "1.0.0"}

# Dashboard Routes
@app.get("/api/dashboard/overview")
async def get_dashboard_overview(current_user: dict = Depends(get_current_user)):
    """Get veterinarian dashboard overview with key metrics"""
    clinic_id = current_user["clinic_id"]
    
    # Get today's appointments
    today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = today_start + timedelta(days=1)
    
    appointments_today = await database.appointments.count_documents({
        "clinic_id": clinic_id,
        "appointment_date": {"$gte": today_start, "$lt": today_end}
    })
    
    # Get pending tasks
    pending_tasks = await database.tasks.count_documents({
        "clinic_id": clinic_id,
        "status": "pending"
    })
    
    # Get unread alerts
    unread_alerts = await database.alerts.count_documents({
        "clinic_id": clinic_id,
        "is_read": False
    })
    
    # Get total active pets
    active_pets = await database.pets.count_documents({
        "clinic_id": clinic_id
    })
    
    return {
        "appointments_today": appointments_today,
        "pending_tasks": pending_tasks,
        "unread_alerts": unread_alerts,
        "active_pets": active_pets,
        "clinic_id": clinic_id
    }

@app.get("/api/appointments/today")
async def get_todays_appointments(current_user: dict = Depends(get_current_user)):
    """Get today's appointments with pet and owner details"""
    clinic_id = current_user["clinic_id"]
    
    today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = today_start + timedelta(days=1)
    
    appointments_cursor = database.appointments.find({
        "clinic_id": clinic_id,
        "appointment_date": {"$gte": today_start, "$lt": today_end}
    }).sort("appointment_date", 1)
    
    appointments = []
    async for apt in appointments_cursor:
        # Convert appointment document
        apt_converted = convert_mongo_doc(apt)
        
        # Get pet details
        pet = await database.pets.find_one({"id": apt["pet_id"]})
        pet_converted = convert_mongo_doc(pet) if pet else None
        
        # Get owner details
        owner = None
        if pet:
            owner = await database.pet_owners.find_one({"id": pet["owner_id"]})
            owner_converted = convert_mongo_doc(owner) if owner else None
        
        # Get veterinarian details
        vet = await database.veterinarians.find_one({"id": apt["veterinarian_id"]})
        vet_converted = convert_mongo_doc(vet) if vet else None
        
        appointments.append({
            **apt_converted,
            "pet": pet_converted,
            "owner": owner_converted,
            "veterinarian": vet_converted
        })
    
    return appointments

@app.get("/api/tasks")
async def get_tasks(current_user: dict = Depends(get_current_user)):
    """Get tasks for the veterinarian"""
    clinic_id = current_user["clinic_id"]
    
    tasks_cursor = database.tasks.find({
        "clinic_id": clinic_id
    }).sort("due_date", 1)
    
    tasks = []
    async for task in tasks_cursor:
        # Convert task document
        task_converted = convert_mongo_doc(task)
        
        # Get pet details if task is related to a pet
        pet = None
        if task.get("pet_id"):
            pet = await database.pets.find_one({"id": task["pet_id"]})
            pet = convert_mongo_doc(pet) if pet else None
        
        tasks.append({
            **task_converted,
            "pet": pet
        })
    
    return tasks

@app.get("/api/alerts")
async def get_alerts(current_user: dict = Depends(get_current_user)):
    """Get alerts for the clinic"""
    clinic_id = current_user["clinic_id"]
    
    alerts_cursor = database.alerts.find({
        "clinic_id": clinic_id
    }).sort("created_at", -1)
    
    alerts = []
    async for alert in alerts_cursor:
        # Convert alert document
        alert_converted = convert_mongo_doc(alert)
        
        # Get pet details if alert is related to a pet
        pet = None
        if alert.get("pet_id"):
            pet = await database.pets.find_one({"id": alert["pet_id"]})
            pet = convert_mongo_doc(pet) if pet else None
        
        alerts.append({
            **alert_converted,
            "pet": pet
        })
    
    return alerts

@app.put("/api/alerts/{alert_id}/read")
async def mark_alert_read(alert_id: str, current_user: dict = Depends(get_current_user)):
    """Mark an alert as read"""
    result = await database.alerts.update_one(
        {"id": alert_id},
        {"$set": {"is_read": True}}
    )
    
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    return {"message": "Alert marked as read"}

@app.put("/api/tasks/{task_id}/status")
async def update_task_status(task_id: str, status: str, current_user: dict = Depends(get_current_user)):
    """Update task status"""
    valid_statuses = ["pending", "in_progress", "completed"]
    if status not in valid_statuses:
        raise HTTPException(status_code=400, detail="Invalid status")
    
    result = await database.tasks.update_one(
        {"id": task_id},
        {"$set": {"status": status}}
    )
    
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return {"message": "Task status updated"}

@app.get("/api/pets")
async def get_pets(current_user: dict = Depends(get_current_user)):
    """Get all pets for the clinic"""
    clinic_id = current_user["clinic_id"]
    
    pets_cursor = database.pets.find({
        "clinic_id": clinic_id
    }).sort("name", 1)
    
    pets = []
    async for pet in pets_cursor:
        # Convert pet document
        pet_converted = convert_mongo_doc(pet)
        
        # Get owner details
        owner = await database.pet_owners.find_one({"id": pet["owner_id"]})
        owner_converted = convert_mongo_doc(owner) if owner else None
        
        pets.append({
            **pet_converted,
            "owner": owner_converted
        })
    
    return pets

@app.get("/api/ai/insights")
async def get_ai_insights(current_user: dict = Depends(get_current_user)):
    """Get AI-powered insights for the dashboard (Mock implementation for MVP)"""
    # This would integrate with Claude API in production
    insights = [
        {
            "type": "prediction",
            "title": "High Appointment Volume Expected",
            "message": "Based on seasonal patterns, expect 25% more appointments next week",
            "confidence": 0.87,
            "action_required": False
        },
        {
            "type": "health_trend",
            "title": "Respiratory Issues Trending",
            "message": "3 pets this week with respiratory symptoms - possible environmental factor",
            "confidence": 0.73,
            "action_required": True
        },
        {
            "type": "efficiency",
            "title": "Optimal Schedule Suggestion",
            "message": "Rearranging afternoon appointments could save 45 minutes",
            "confidence": 0.91,
            "action_required": False
        }
    ]
    
    return insights

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)