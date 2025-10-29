

## 📄 **README.md**

```markdown
# 🕒 Cron Expression Parser

A simple command-line tool that parses a standard 5-field cron expression and expands each field into its explicit numeric values.

Example input:
```

*/15 0 1,15 * 1-5 /usr/bin/find

```
Example output:
```

minute        0 15 30 45
hour          0
day of month  1 15
month         1 2 3 4 5 6 7 8 9 10 11 12
day of week   1 2 3 4 5
command       /usr/bin/find

````

---

## 🧩 Features

- Supports the standard 5 cron fields:
  1. minute (0–59)
  2. hour (0–23)
  3. day of month (1–31)
  4. month (1–12)
  5. day of week (0–6, where 0 = Sunday)
- Expands shorthand notations:
  - `*` → every value in range  
  - `*/N` → every Nth value (e.g. `*/15` = every 15 minutes)  
  - `A-B` → range from A to B inclusive  
  - `A,B,C` → list of explicit values  
- Outputs results in a clean, readable table format.

---

## ⚙️ Installation & Setup

### 1. Clone or download this repository
```bash
git clone https://github.com/<your-username>/cron-parser.git
cd cron-parser
````

### 2. Run with Python 3



Make sure your system recognizes `python3` or `python`:

```bash
python3 --version
```

Then run:

```bash
python3 cron_parser.py "*/15 0 1,15 * 1-5 /usr/bin/find"
```

or, depending on your setup:

```bash
python cron_parser.py "*/15 0 1,15 * 1-5 /usr/bin/find"
```

---

## 🧠 Usage Examples

| Command                                                        | Description                                |
| -------------------------------------------------------------- | ------------------------------------------ |
| `python cron_parser.py "* * * * * echo hello"`                 | Every minute of every day                  |
| `python cron_parser.py "0 0 * * * /bin/backup"`                | Every day at midnight                      |
| `python cron_parser.py "*/5 9-17 * * 1-5 /usr/bin/check_mail"` | Every 5 minutes during work hours, Mon–Fri |
| `python cron_parser.py "0 0 1,15 * * /usr/bin/report"`         | On the 1st and 15th of every month         |

---

## 🧪 Testing

You can quickly test different cron strings in your terminal.

Example:

```bash
python3 cron_parser.py "*/30 6-18 * * 0-6 /bin/echo good-morning"
```

Output:

```
minute        0 30
hour          6 7 8 9 10 11 12 13 14 15 16 17 18
day of month  1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
month         1 2 3 4 5 6 7 8 9 10 11 12
day of week   0 1 2 3 4 5 6
command       /bin/echo good-morning
```

---

## 🧩 Project Structure

```
.
├── cron_parser.py     # Main script
├── README.md          # Project documentation
└── test_cron_parser.py (optional)  # Add later for unit tests
```

---

## 🧰 Implementation Details

The script:

* Reads the cron string from `sys.argv[1]`
* Parses and expands each field based on its allowed range
* Handles `*`, `*/N`, `A-B`, and `A,B,C` formats
* Uses Python’s `set` for deduplication and `sorted()` for ordered output

Complexity:

* **Time:** O(n + r log r) where r = number of expanded values
* **Space:** O(r)

---

## ⚠️ Notes

* Only supports *standard 5-field cron format* + command.
* Special expressions like `@yearly`, `@reboot`, etc. are not implemented.
* Tested on Python 3.8+.

---

