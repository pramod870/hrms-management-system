# 🚀 HRMS Application - Start Here!

## ✅ Status: Ready to Run!

Your HRMS application is now fully set up and ready to run!

- ✅ Backend: Python dependencies installed
- ✅ Frontend: Node packages installed (1317 packages)
- ✅ Database: Models ready
- ✅ Configuration: All set

---

## 🎯 Quick Start (2 Terminals)

### Terminal 1 - Backend
```bash
cd "/home/pramod/Documents/Pramod Resume/15 days/HRMS/backend"
source venv/bin/activate
python run.py
```

Expected output:
```
Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### Terminal 2 - Frontend
```bash
cd "/home/pramod/Documents/Pramod Resume/15 days/HRMS/frontend"
npm start
```

Expected output:
```
Compiled successfully!
webpack compiled
On Your Network: http://localhost:3000
```

### Browser
```
http://localhost:3000
```

---

## 🔐 Login Credentials

| Role | Username | Password |
|------|----------|----------|
| Employee | emp1 | password123 |
| Manager | mgr1 | password123 |
| Admin | admin | password123 |

---

## 🌐 URLs

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000

---

## ✨ Features to Test

1. **Employee**
   - Apply for leave
   - View leave history
   - Upload documents
   - Cancel pending leave

2. **Manager**
   - View pending approvals
   - Approve/reject leaves
   - Add comments
   - View team calendar

3. **Admin**
   - View statistics
   - Manage users
   - Create leave types
   - Set leave balances

---

## 🔧 Troubleshooting

### Backend Won't Start?
```bash
# Check if port 5000 is in use
lsof -i :5000
kill -9 <PID>

# Try again
python run.py
```

### Frontend Won't Start?
```bash
# Check if port 3000 is in use
lsof -i :3000
kill -9 <PID>

# Try again
npm start
```

### npm Install Error?
```bash
cd frontend
npm install --legacy-peer-deps --force
npm start
```

### Python venv Issue?
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

---

## 📱 Browser Issues

- Use Chrome/Firefox for best compatibility
- Clear browser cache if seeing old UI
- Open http://localhost:3000 (not 5000!)

---

## 🎯 Next Steps

### After Testing Phase 3:
1. Verify all workflows work
2. Test with different user roles
3. Check database is initializing
4. Review logs for any errors

### For Phase 4 (Days 11-15):
1. Read: `PHASE_4_DECISION_GUIDE.md`
2. Plan: Which features to add (Calendar, Reporting, etc.)
3. Implement: Follow `PHASE_4_PLAN.md`

---

## 📚 Documentation

- `RUN_ME.md` - Quick reference
- `SETUP_GUIDE.md` - Detailed setup
- `PHASE_4_DECISION_GUIDE.md` - What's next
- `PHASE_4_PLAN.md` - Phase 4 details
- `API_DOCUMENTATION.md` - API endpoints

---

## ✅ Checklist Before Running

- [ ] Backend terminal opened
- [ ] Frontend terminal opened
- [ ] Backend running (python run.py)
- [ ] Frontend running (npm start)
- [ ] Browser opened (http://localhost:3000)
- [ ] Can login with test credentials
- [ ] Can navigate between pages

---

## 🎊 You're All Set!

Everything is ready. Just run the two terminal commands above and start testing!

**Enjoy your HRMS Application! 🎉**
