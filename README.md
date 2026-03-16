<div align="center">

```
██████╗ ██╗  ██╗███████╗███████╗██╗    ██╗ ██████╗ ██████╗ ██████╗
██╔══██╗██║  ██║██╔════╝██╔════╝██║    ██║██╔═══██╗██╔══██╗██╔══██╗
██████╔╝███████║███████╗███████╗██║ █╗ ██║██║   ██║██████╔╝██║  ██║
██╔═══╝ ╚════██║╚════██║╚════██║██║███╗██║██║   ██║██╔══██╗██║  ██║
██║          ██║███████║███████║╚███╔███╔╝╚██████╔╝██║  ██║██████╔╝
╚═╝          ╚═╝╚══════╝╚══════╝ ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝

 ██████╗ ███████╗███╗   ██╗███████╗██████╗  █████╗ ████████╗ ██████╗ ██████╗
██╔════╝ ██╔════╝████╗  ██║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔══██╗
██║  ███╗█████╗  ██╔██╗ ██║█████╗  ██████╔╝███████║   ██║   ██║   ██║██████╔╝
██║   ██║██╔══╝  ██║╚██╗██║██╔══╝  ██╔══██╗██╔══██║   ██║   ██║   ██║██╔══██╗
╚██████╔╝███████╗██║ ╚████║███████╗██║  ██║██║  ██║   ██║   ╚██████╔╝██║  ██║
 ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝
```

### 🔐 *The only password tool built by a developer who feared NOTHING* 🔐

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-ZERO-00C851?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-LEGENDARY-FF6B35?style=for-the-badge)
![Lines of Code](https://img.shields.io/badge/Lines_of_Code-20-purple?style=for-the-badge)
![Hackers Stopped](https://img.shields.io/badge/Hackers_Stopped-∞-red?style=for-the-badge)

</div>

---

<div align="center">

## ⚡ WHAT IS THIS? ⚡

</div>

> *"I needed a password. I didn't want to think. I wrote this in 20 lines of Python.*
> *Now my accounts are untouchable. You're welcome."*

This is a **blazing fast**, **zero-dependency**, **absolutely unhinged** password generator written in pure Python. No npm. No pip install. No Docker. No Kubernetes cluster. Just `python` and **raw chaos energy**.

---

## 🚀 FOUR MODES OF DESTRUCTION

| # | Mode | Example Output | Security Level |
|---|------|---------------|----------------|
| `1` | 2-digit | `47` | 🟡 Brave |
| `2` | 4-digit | `8392` | 🟠 Solid |
| `3` | 6-digit | `739204` | 🔴 Unbreakable* |
| `4` | Word mode | `dragon_fire_99` | 🟣 **GOD TIER** |

> *\*relatively speaking*

---

## 🛠️ INSTALLATION (it's literally just cloning)

```bash
# Step 1 — Clone this masterpiece
git clone https://github.com/YOUR_USERNAME/password-generator.git

# Step 2 — Navigate in
cd password-generator

# Step 3 — CREATE YOUR WORDLIST (for mode 4)
echo -e "dragon\nhacker\nultimate\ncoffee\nthunder" > password_list

# Step 4 — UNLEASH IT
python password_generator.py
```

**Requirements:** Python 3.x  
**Other requirements:** None. Absolutely none. We are free.

---

## 💻 USAGE

```
$ python password_generator.py

1. 2 digit password
2. 4 digit password
3. 6 digit password
4. random digit/word password

enter your command: 3
your password is 582930
```

Done. That's it. That's the whole thing.

---

## 🧠 THE SOURCE CODE (all 20 lines of divinity)

```python
## RANDOM PASSWORD GENERATOR
lis = [1,2,3,4]
import random

print("1. 2 digit password")
print("2. 4 digit password")
print("3. 6 digit password")
print("4. random digit/word password")

ask = int(input("enter your command: "))

if ask not in lis:
        print("enter a valid command")
elif ask == 1:
            print(f"your password is {random.randint(10,99)}")
elif ask == 2:
            print(f"your password is {random.randint(1000,9999)}")
elif ask == 3:
            print(f"your password is {random.randint(100000,999999)}")
elif ask == 4:
        with open("password_list") as f:
                read = f.readlines()
                print(f"your random digit and word password is ({random.choice(read).strip()})")
```

> *20 lines. Zero nonsense. Pure power.*

---

## 📊 PROJECT STATS

```
Total Files         : 1
Total Lines         : 20
Dependencies        : 0
Time to Run         : < 1 second
Hackers Defeated    : Countless
Developer Sleep Loss: 0 hours
```

---

## 🗺️ ROADMAP

- [x] Generate 2-digit passwords
- [x] Generate 4-digit passwords
- [x] Generate 6-digit passwords
- [x] Generate word-based passwords
- [ ] Take over the world
- [ ] Add GUI (maybe... probably not)
- [ ] 8-digit mode for the paranoid

---

## 🤝 CONTRIBUTING

Found a bug? Want to add a feature?

1. Fork it
2. Create your branch (`git checkout -b feature/amazing`)
3. Commit your changes (`git commit -m 'Add something amazing'`)
4. Push to the branch (`git push origin feature/amazing`)
5. Open a Pull Request

All contributions welcome. Even tiny ones. We don't judge here.

---

## 📄 LICENSE

MIT License — do whatever you want with it. Free as in freedom. Free as in zero cost.

---

<div align="center">

**Made with ❤️, Python, and absolutely zero fear**

*If this helped you, leave a ⭐ — it costs nothing and means everything*

</div>