# ❤️ Heart Rate Zone Calculator

A beginner-friendly Python sports-science project that estimates an athlete's maximum heart rate and classifies their current heart rate into five training zones.

This project is part of my **Sports Performance & Sports Data Analytics Python Portfolio**.

---

## 🎯 Project Objective

The purpose of this project is to practice Python programming while applying a basic exercise-physiology concept.

The program:

- Collects athlete information
- Estimates maximum heart rate
- Calculates five heart-rate zones
- Accepts current heart rate
- Calculates current HR as a percentage of estimated HRmax
- Identifies the athlete's current training zone

---

## 📊 Data Flow

```text
Athlete Information
        ↓
Age
        ↓
Estimated HRmax
        ↓
Heart Rate Zones
        ↓
Current Heart Rate
        ↓
% of HRmax
        ↓
Training Zone
        ↓
Performance Report
```

---

## 🧮 Maximum Heart Rate

This educational project uses:

```text
Estimated HRmax = 220 - Age
```

For example:

```text
Age = 22

HRmax = 220 - 22
      = 198 bpm
```

---

## ❤️ Heart Rate Zones

The project divides estimated HRmax into five zones:

| Zone | Intensity | Purpose |
|---|---:|---|
| Zone 1 | 50–60% | Recovery |
| Zone 2 | 60–70% | Aerobic |
| Zone 3 | 70–80% | Tempo |
| Zone 4 | 80–90% | Threshold |
| Zone 5 | 90–100% | High Intensity |

---

## 📐 Current Heart Rate Calculation

The percentage of estimated maximum heart rate is calculated as:

```text
% HRmax = Current HR ÷ Estimated HRmax × 100
```

Example:

```text
Current HR = 145 bpm
Estimated HRmax = 198 bpm

145 ÷ 198 × 100
= 73.2%
```

Therefore:

```text
Training Zone = Zone 3 - Tempo
```

---

## 🐍 Python Concepts Used

This project demonstrates:

- Variables
- User input
- Integer conversion
- Floating-point calculations
- Lists
- Tuples
- `for` loops
- `if / elif / else`
- Mathematical operations
- String formatting
- Formatted tables

---

## 📁 Project Structure

```text
heart-rate-zone-calculator/
│
├── heart_rate_zones.py
├── README.md
├── LICENSE
└── .gitignore
```

---

## ▶️ How to Run

Open your terminal inside the project directory.

Run:

```bash
python heart_rate_zones.py
```

---

## 💻 Example

### Input

```text
Enter athlete name: Rahul
Enter athlete age: 22
Enter current heart rate (bpm): 145
```

### Output

```text
=======================================================
           HEART RATE ZONE CALCULATOR
=======================================================

=======================================================
ATHLETE INFORMATION
=======================================================
Athlete Name : Rahul
Age          : 22
Estimated Max HR : 198 bpm

===========================================================================
HEART RATE TRAINING ZONES
===========================================================================
Zone                      Intensity        Heart Rate
---------------------------------------------------------------------------
Zone 1 - Recovery         50-60%           99-119 bpm
Zone 2 - Aerobic          60-70%           119-139 bpm
Zone 3 - Tempo            70-80%           139-158 bpm
Zone 4 - Threshold        80-90%           158-178 bpm
Zone 5 - High Intensity   90-100%          178-198 bpm

=======================================================
CURRENT HEART RATE ANALYSIS
=======================================================
Current Heart Rate : 145 bpm
Maximum Heart Rate : 198 bpm
Percentage of Max HR : 73.2%
Current Training Zone : Zone 3 - Tempo

=======================================================
Train Smart • Monitor Intensity • Recover Well
=======================================================
```

---

## 🔬 Sports Science Application

Heart-rate zones can be used as a basic framework for monitoring cardiovascular exercise intensity.

Potential applications include:

- Endurance training
- Conditioning sessions
- Recovery monitoring
- Interval training
- Training-intensity classification
- Athlete monitoring systems

---

## 🚀 Future Improvements

Future versions could include:

- [ ] Measured HRmax instead of age-predicted HRmax
- [ ] Resting heart rate
- [ ] Heart Rate Reserve (HRR)
- [ ] Karvonen method
- [ ] Lactate-threshold HR zones
- [ ] Training-session HR data
- [ ] CSV athlete datasets
- [ ] Pandas analysis
- [ ] Matplotlib visualization
- [ ] Weekly HR-zone distribution
- [ ] Athlete monitoring dashboard

---

## ⚠️ Scientific Limitation

The `220 - age` equation is a simple population-level estimate and can have substantial individual error.

Therefore, this project is intended for **programming and educational purposes**, not as a precise individualized method for prescribing training intensity.

For advanced athlete analytics, measured HRmax, resting HR, heart-rate reserve, lactate threshold, or sport-specific physiological testing can provide more individualized information.

---

## 📚 Project Information

**Project:** Day 5 — Heart Rate Zone Calculator  
**Field:** Sports Science + Python  
**Level:** Beginner  
**Language:** Python

---

## 👨‍💻 Author

**Abhishek Tomar**

Strength & Conditioning | Sports Performance | Sports Analytics | Python

---

## 📜 License

This project is licensed under the **MIT