# 🚀 HRMS - RUN APPLICATION

## सबसे आसान तरीका (Easiest Way)

```bash
cd "/home/pramod/Documents/Pramod Resume/15 days/HRMS"
bash setup_and_run.sh
```

Then choose option from the menu.

---

## Quick Commands

### If First Time Setup:
```bash
bash setup_and_run.sh
# Choose option 1 for complete setup
# Then choose option 6 or 7 to run
```

### If Already Setup:

**Terminal 1 (Backend):**
```bash
cd backend
source venv/bin/activate
python run.py
```

**Terminal 2 (Frontend):**
```bash
cd frontend
npm start
```

**Browser:**
```
http://localhost:3000
```

---

## Test Credentials

- **Employee**: `emp1` / `password123`
- **Manager**: `mgr1` / `password123`
- **Admin**: `admin` / `password123`

---

## URLs

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

---

## Quick Setup (No Menu)

```bash
bash quick_start.sh
```

Then follow instructions.

---

## Manual Setup

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run.py

# Frontend (in new terminal)
cd frontend
npm install
cp .env.example .env
npm start

# Open browser
http://localhost:3000
```

---

## Troubleshooting

**Port already in use?**
```bash
lsof -i :5000
kill -9 <PID>
```

**Python not found?**
```bash
python3 --version
```

**npm not installed?**
```bash
npm install -g npm
```

---

## What Next?

1. ✅ Backend running on http://localhost:5000
2. ✅ Frontend running on http://localhost:3000
3. ✅ Login and test
4. ✅ Continue with Phase 4 (Days 11-15)

---

**For detailed guide:** See `docs/SETUP_GUIDE.md`
