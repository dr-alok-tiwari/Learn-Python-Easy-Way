"""
Learn Python Easy Way
PGDM-BDA | Introduction to Programming and Tools
A Streamlit teaching app for first-time Python learners.
By Dr Alok Tiwari

Run:
    streamlit run app.py
"""

from __future__ import annotations

from datetime import datetime
from textwrap import dedent
import hashlib

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# -----------------------------------------------------------------------------
# App configuration
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Learn Python Easy Way | PGDM-BDA",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded",
)

APP_NAME = "Learn Python Easy Way"
APP_TAGLINE = "A neat, simple, error-first Python learning studio for management students."
COURSE_NAME = "PGDM-BDA | Introduction to Programming and Tools"
FACULTY = "Dr Alok Tiwari"
COPYRIGHT = "Copyright © Dr Alok Tiwari"

# -----------------------------------------------------------------------------
# Styling
# -----------------------------------------------------------------------------
def inject_css() -> None:
    st.markdown(
        """
        <style>
        :root {
            --saffron: #ff8a00;
            --saffron-dark: #d76700;
            --saffron-soft: #fff3df;
            --saffron-pale: #fffaf2;
            --ink: #1f2937;
            --muted: #64748b;
            --line: rgba(255, 138, 0, 0.22);
            --good: #168a45;
            --bad: #c0392b;
            --blue: #2563eb;
            --purple: #7c3aed;
            --card: rgba(255,255,255,0.92);
            --shadow: 0 12px 30px rgba(100, 62, 10, 0.09);
        }

        .stApp {
            background:
                radial-gradient(circle at 12% 5%, rgba(255, 138, 0, 0.16), transparent 25%),
                radial-gradient(circle at 92% 18%, rgba(255, 190, 90, 0.18), transparent 28%),
                linear-gradient(180deg, #fffaf2 0%, #ffffff 42%, #fff8ed 100%);
            color: var(--ink);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #ffffff 0%, #fff6e7 100%);
            border-right: 1px solid rgba(255, 138, 0, 0.25);
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span {
            color: #3f2a0b !important;
        }

        div[data-testid="stRadio"] label {
            padding: 0.18rem 0.25rem;
            border-radius: 0.65rem;
        }

        .hero {
            position: relative;
            overflow: hidden;
            padding: 2.3rem 2.2rem;
            border-radius: 1.6rem;
            background:
                linear-gradient(135deg, rgba(255,255,255,0.94) 0%, rgba(255,243,223,0.94) 55%, rgba(255,190,90,0.62) 100%);
            border: 1px solid rgba(255, 138, 0, 0.28);
            box-shadow: var(--shadow);
            margin-bottom: 1.25rem;
        }

        .hero:after {
            content: "";
            position: absolute;
            height: 220px;
            width: 220px;
            border-radius: 50%;
            background: rgba(255, 138, 0, 0.18);
            right: -70px;
            top: -60px;
        }

        .hero h1 {
            font-size: 3rem;
            letter-spacing: -0.055em;
            line-height: 1.02;
            margin: 0;
            color: #301d05;
        }

        .hero .accent {
            color: var(--saffron-dark);
        }

        .hero p {
            max-width: 860px;
            color: #58442b;
            font-size: 1.12rem;
            line-height: 1.65;
            margin-top: 0.85rem;
        }

        .pill-row { margin-top: 1rem; }
        .pill {
            display: inline-flex;
            gap: 0.35rem;
            align-items: center;
            padding: 0.44rem 0.72rem;
            margin: 0.16rem 0.12rem;
            border-radius: 999px;
            background: #ffffff;
            border: 1px solid rgba(255, 138, 0, 0.26);
            color: #57340a;
            font-weight: 700;
            font-size: 0.88rem;
            box-shadow: 0 3px 12px rgba(122, 75, 10, 0.06);
        }

        .page-title {
            font-size: 2.15rem;
            letter-spacing: -0.035em;
            line-height: 1.12;
            margin: 0.2rem 0 0.25rem 0;
            color: #2b1b06;
            font-weight: 900;
        }

        .page-subtitle {
            color: var(--muted);
            font-size: 1.04rem;
            line-height: 1.55;
            margin-bottom: 1rem;
        }

        .card {
            background: var(--card);
            border: 1px solid rgba(255, 138, 0, 0.18);
            border-radius: 1.1rem;
            padding: 1.05rem 1.1rem;
            box-shadow: 0 9px 24px rgba(88, 58, 18, 0.06);
            margin: 0.75rem 0;
        }

        .small-card {
            background: #ffffff;
            border: 1px solid rgba(255, 138, 0, 0.18);
            border-radius: 1rem;
            padding: 1rem;
            min-height: 132px;
            box-shadow: 0 7px 18px rgba(88, 58, 18, 0.055);
        }

        .small-card h3 {
            margin: 0 0 0.45rem 0;
            color: #3f2a0b;
            font-size: 1.02rem;
        }

        .small-card p {
            color: #5f6b7a;
            margin: 0;
            line-height: 1.5;
            font-size: 0.94rem;
        }

        .callout {
            padding: 1rem 1.1rem;
            border-radius: 1rem;
            margin: 0.8rem 0;
            border: 1px solid rgba(0,0,0,0.05);
            box-shadow: 0 6px 18px rgba(88,58,18,0.045);
        }
        .concept { background: #fff7e8; border-left: 7px solid var(--saffron); }
        .error { background: #fff0ed; border-left: 7px solid var(--bad); }
        .fix { background: #eefcf3; border-left: 7px solid var(--good); }
        .business { background: #eef6ff; border-left: 7px solid var(--blue); }
        .activity { background: #faf5ff; border-left: 7px solid var(--purple); }
        .note { background: #ffffff; border-left: 7px solid #94a3b8; }

        .callout b { color: #2b1b06; }

        .grid-3 {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.85rem;
            margin: 0.85rem 0;
        }
        .grid-4 {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.85rem;
            margin: 0.85rem 0;
        }
        @media (max-width: 900px) {
            .grid-3, .grid-4 { grid-template-columns: 1fr; }
            .hero h1 { font-size: 2.15rem; }
        }

        .diagram {
            background: #ffffff;
            border: 1px solid rgba(255,138,0,0.22);
            border-radius: 1.1rem;
            padding: 1rem;
            box-shadow: 0 8px 22px rgba(88,58,18,0.055);
            margin: 0.8rem 0 1rem 0;
        }

        .flow {
            display: flex;
            gap: 0.55rem;
            align-items: stretch;
            justify-content: space-between;
            flex-wrap: wrap;
        }
        .node {
            flex: 1 1 145px;
            min-width: 145px;
            text-align: center;
            padding: 0.9rem 0.8rem;
            border-radius: 0.95rem;
            background: linear-gradient(180deg, #fffdfa 0%, #fff4df 100%);
            border: 1px solid rgba(255,138,0,0.28);
            color: #482b07;
            font-weight: 800;
        }
        .node span {
            display: block;
            color: #687386;
            font-weight: 500;
            font-size: 0.82rem;
            margin-top: 0.3rem;
        }
        .arrow {
            display: flex;
            align-items: center;
            justify-content: center;
            color: var(--saffron-dark);
            font-weight: 900;
            font-size: 1.25rem;
            padding: 0.2rem;
        }

        .wrong-label, .right-label {
            display: inline-block;
            padding: 0.22rem 0.55rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 800;
            margin-bottom: 0.35rem;
        }
        .wrong-label { background: #ffe9e5; color: #a33022; }
        .right-label { background: #e6faee; color: #116535; }

        .cheat {
            background: #111827;
            color: #f8fafc;
            border-radius: 1rem;
            padding: 1rem 1.1rem;
            line-height: 1.55;
            font-size: 0.95rem;
            border: 1px solid rgba(255,255,255,0.08);
        }

        .footer {
            color: #7b6b5b;
            text-align: center;
            padding: 1.5rem 0 0.7rem 0;
            font-size: 0.88rem;
        }

        div[data-testid="stMetric"] {
            background: #ffffff;
            border: 1px solid rgba(255,138,0,0.18);
            padding: 0.7rem 0.85rem;
            border-radius: 1rem;
            box-shadow: 0 6px 16px rgba(88,58,18,0.05);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def html(block: str) -> None:
    st.markdown(block, unsafe_allow_html=True)


def hero() -> None:
    html(
        f"""
        <div class="hero">
            <h1>{APP_NAME}: <span class="accent">Python without fear</span></h1>
            <p>{APP_TAGLINE}<br>
            Designed for <b>{COURSE_NAME}</b>, especially for learners who are new to programming and want Python to feel practical, visual, and useful.</p>
            <div class="pill-row">
                <span class="pill">🐍 Python first</span>
                <span class="pill">🧯 Learn by errors</span>
                <span class="pill">📊 Business analytics examples</span>
                <span class="pill">🧠 No CS background needed</span>
                <span class="pill">👨‍🏫 {FACULTY}</span>
            </div>
        </div>
        """
    )


def page_header(title: str, subtitle: str) -> None:
    html(f'<div class="page-title">{title}</div><div class="page-subtitle">{subtitle}</div>')


def callout(kind: str, title: str, body: str) -> None:
    html(f'<div class="callout {kind}"><b>{title}</b><br>{body}</div>')


def grid_cards(cards: list[tuple[str, str]]) -> None:
    blocks = []
    for title, text in cards:
        blocks.append(f'<div class="small-card"><h3>{title}</h3><p>{text}</p></div>')
    html('<div class="grid-3">' + ''.join(blocks) + '</div>')


def flow_diagram(nodes: list[tuple[str, str]]) -> None:
    parts = []
    for idx, (title, desc) in enumerate(nodes):
        parts.append(f'<div class="node">{title}<span>{desc}</span></div>')
        if idx < len(nodes) - 1:
            parts.append('<div class="arrow">→</div>')
    html('<div class="diagram"><div class="flow">' + ''.join(parts) + '</div></div>')


def reveal_pair(title: str, wrong_code: str, why_wrong: str, right_code: str, memory_tip: str = "") -> None:
    """Show wrong code first and reveal the correction without nesting expanders.

    Streamlit does not allow an expander inside another expander. This helper is
    used both inside and outside expanders, so the reveal interaction uses a
    toggle rather than an inner expander.
    """
    safe_key = hashlib.md5(f"{title}|{wrong_code}|{right_code}".encode("utf-8")).hexdigest()[:12]
    with st.container(border=True):
        html(f"<b>{title}</b><br><span class='wrong-label'>Wrong code shown first</span>")
        st.code(dedent(wrong_code).strip(), language="python")
        callout("error", "Why this is wrong", why_wrong)
        show_answer = st.toggle(
            "✅ Click to reveal the right option and explanation",
            key=f"reveal_{safe_key}",
        )
        if show_answer:
            html("<span class='right-label'>Right option</span>")
            st.code(dedent(right_code).strip(), language="python")
            if memory_tip:
                callout("fix", "Memory tip", memory_tip)


def code_explain(code: str, language: str = "python") -> None:
    st.code(dedent(code).strip(), language=language)


# -----------------------------------------------------------------------------
# Reusable learning content
# -----------------------------------------------------------------------------

ERROR_LIBRARY = [
    {
        "name": "SyntaxError",
        "category": "Code grammar",
        "meaning": "Python grammar is broken. Something is missing or placed incorrectly.",
        "wrong": 'print("Hello Python!)',
        "why": "The text starts with a quote but does not close with a matching quote.",
        "right": 'print("Hello Python!")',
        "tip": "When Python says SyntaxError, check quotes, brackets, commas, and colons first.",
    },
    {
        "name": "IndentationError",
        "category": "Code spacing",
        "meaning": "Python expected proper spacing at the beginning of a line.",
        "wrong": 'sales = 75000\nif sales > 50000:\nprint("Good performance")',
        "why": "The print line must be indented because it belongs inside the if block.",
        "right": 'sales = 75000\nif sales > 50000:\n    print("Good performance")',
        "tip": "Indentation means belongingness in Python.",
    },
    {
        "name": "TabError",
        "category": "Code spacing",
        "meaning": "Tabs and spaces are mixed in indentation.",
        "wrong": 'if True:\n\tprint("Line one")\n    print("Line two")',
        "why": "One line uses a tab and another uses spaces. Python cannot safely understand the block.",
        "right": 'if True:\n    print("Line one")\n    print("Line two")',
        "tip": "Use spaces consistently. Most editors can convert tabs to spaces.",
    },
    {
        "name": "NameError",
        "category": "Names and variables",
        "meaning": "Python sees a name but does not know what it refers to.",
        "wrong": 'print(total_sales)',
        "why": "The variable total_sales was never created before it was used.",
        "right": 'total_sales = 50000\nprint(total_sales)',
        "tip": "Create before you use.",
    },
    {
        "name": "UnboundLocalError",
        "category": "Names and variables",
        "meaning": "A local variable is used before Python has assigned a value to it inside a function.",
        "wrong": 'def update_sales():\n    print(sales)\n    sales = 10000\n\nupdate_sales()',
        "why": "Because sales is assigned inside the function, Python treats it as local there. It is printed before assignment.",
        "right": 'def update_sales():\n    sales = 10000\n    print(sales)\n\nupdate_sales()',
        "tip": "Inside functions, assign local values before using them.",
    },
    {
        "name": "TypeError",
        "category": "Data type mismatch",
        "meaning": "Python is trying to combine incompatible types of values.",
        "wrong": 'marks = "90"\nbonus = 5\nprint(marks + bonus)',
        "why": "The value '90' is text, while 5 is a number. Python cannot add text and number directly.",
        "right": 'marks = "90"\nbonus = 5\nprint(int(marks) + bonus)',
        "tip": "Check the type before doing calculations.",
    },
    {
        "name": "ValueError",
        "category": "Wrong value",
        "meaning": "The type conversion is possible in theory, but the actual value is unsuitable.",
        "wrong": 'price = "five hundred"\nprint(int(price))',
        "why": "Python cannot convert the words 'five hundred' into an integer automatically.",
        "right": 'price = "500"\nprint(int(price))',
        "tip": "Numbers written as words are still text.",
    },
    {
        "name": "IndexError",
        "category": "Collections",
        "meaning": "You are asking for a list position that does not exist.",
        "wrong": 'sales = [100, 200, 300]\nprint(sales[3])',
        "why": "The list has positions 0, 1, and 2. Position 3 does not exist.",
        "right": 'sales = [100, 200, 300]\nprint(sales[2])',
        "tip": "Python starts counting from 0.",
    },
    {
        "name": "KeyError",
        "category": "Collections and Pandas",
        "meaning": "You are asking for a dictionary key or DataFrame column that is not present.",
        "wrong": 'student = {"name": "Riya", "marks": 86}\nprint(student["Name"])',
        "why": "The dictionary has 'name', not 'Name'. Python treats uppercase and lowercase as different.",
        "right": 'student = {"name": "Riya", "marks": 86}\nprint(student["name"])',
        "tip": "Dictionary keys and column names must match exactly.",
    },
    {
        "name": "AttributeError",
        "category": "Objects and methods",
        "meaning": "You are using a method that does not belong to that object.",
        "wrong": 'sales = [100, 200, 300]\nsales.upper()',
        "why": "upper() is used for text, not for lists.",
        "right": 'city = "goa"\nprint(city.upper())',
        "tip": "Methods depend on the type of object.",
    },
    {
        "name": "ModuleNotFoundError",
        "category": "Imports and libraries",
        "meaning": "Python cannot find the library you are trying to import.",
        "wrong": 'import panda',
        "why": "The library name is pandas, not panda.",
        "right": 'import pandas as pd',
        "tip": "Check exact library spelling and whether it is installed.",
    },
    {
        "name": "ImportError",
        "category": "Imports and libraries",
        "meaning": "Python found the package but could not import the requested object from it.",
        "wrong": 'from math import average',
        "why": "The math module does not contain a function named average.",
        "right": 'numbers = [10, 20, 30]\nprint(sum(numbers) / len(numbers))',
        "tip": "Check documentation or use dir(module) to see what is available.",
    },
    {
        "name": "ZeroDivisionError",
        "category": "Math",
        "meaning": "Python cannot divide by zero.",
        "wrong": 'revenue = 50000\ncustomers = 0\nprint(revenue / customers)',
        "why": "Division by zero is mathematically undefined.",
        "right": 'revenue = 50000\ncustomers = 0\nif customers > 0:\n    print(revenue / customers)\nelse:\n    print("No customers available")',
        "tip": "Before division, check whether the denominator can be zero.",
    },
    {
        "name": "FileNotFoundError",
        "category": "Files",
        "meaning": "Python cannot find the file at the path you gave.",
        "wrong": 'with open("sales_2026.csv") as file:\n    print(file.read())',
        "why": "The file may not be in the same folder as the app, or the name may be different.",
        "right": 'import os\nprint(os.listdir())\n# Then use the exact file name that appears in the folder.',
        "tip": "Check folder, file name, spelling, and extension.",
    },
    {
        "name": "PermissionError",
        "category": "Files and operating system",
        "meaning": "Python found the file or folder but does not have permission to access it.",
        "wrong": 'with open("/restricted/report.txt", "w") as file:\n    file.write("hello")',
        "why": "The folder may be protected, read-only, or locked by another program.",
        "right": 'with open("my_report.txt", "w") as file:\n    file.write("hello")',
        "tip": "Write to a folder where you have access, such as your project folder.",
    },
    {
        "name": "IsADirectoryError",
        "category": "Files",
        "meaning": "Python expected a file but received a folder path.",
        "wrong": 'with open("data_folder") as file:\n    print(file.read())',
        "why": "open() reads files, not folders.",
        "right": 'import os\nprint(os.listdir("data_folder"))\n# Then open a specific file inside that folder.',
        "tip": "A folder contains files. Open the file, not the folder.",
    },
    {
        "name": "NotADirectoryError",
        "category": "Files",
        "meaning": "Python expected a folder in the path but found a file instead.",
        "wrong": 'with open("sales.csv/january.csv") as file:\n    print(file.read())',
        "why": "sales.csv is a file, so it cannot contain january.csv inside it.",
        "right": 'with open("january.csv") as file:\n    print(file.read())',
        "tip": "Read paths slowly from left to right.",
    },
    {
        "name": "OSError",
        "category": "Files and operating system",
        "meaning": "A general operating-system level problem occurred.",
        "wrong": 'open("bad/path/that/cannot/be/used?.csv")',
        "why": "The path may be invalid for the operating system.",
        "right": 'from pathlib import Path\npath = Path("data") / "sales.csv"\nprint(path)',
        "tip": "Use simple paths first. Use pathlib for safer path creation.",
    },
    {
        "name": "AssertionError",
        "category": "Testing assumptions",
        "meaning": "An assumption written with assert failed.",
        "wrong": 'marks = 105\nassert marks <= 100',
        "why": "The code assumed marks cannot exceed 100, but marks is 105.",
        "right": 'marks = 95\nassert marks <= 100',
        "tip": "Assertions are checks. They fail when your assumption is false.",
    },
    {
        "name": "RecursionError",
        "category": "Functions",
        "meaning": "A function keeps calling itself without stopping.",
        "wrong": 'def repeat():\n    return repeat()\n\nrepeat()',
        "why": "There is no stopping condition, so Python keeps going deeper.",
        "right": 'def countdown(n):\n    if n == 0:\n        return "Done"\n    return countdown(n - 1)\n\nprint(countdown(3))',
        "tip": "Every recursive function needs a clear stopping condition.",
    },
    {
        "name": "RuntimeError",
        "category": "General runtime",
        "meaning": "Something went wrong while running, but it does not fit a more specific error.",
        "wrong": 'raise RuntimeError("Dashboard calculation failed")',
        "why": "RuntimeError is often raised manually or by libraries when a runtime process fails.",
        "right": 'try:\n    raise RuntimeError("Dashboard calculation failed")\nexcept RuntimeError as e:\n    print("Handled:", e)',
        "tip": "For library errors, read the full message after RuntimeError.",
    },
    {
        "name": "StopIteration",
        "category": "Iterators",
        "meaning": "Python tried to get another item from an iterator, but no item is left.",
        "wrong": 'items = iter(["A"])\nprint(next(items))\nprint(next(items))',
        "why": "The iterator has only one item. The second next() has nothing to return.",
        "right": 'for item in ["A"]:\n    print(item)',
        "tip": "For beginners, use for-loops instead of manual next().",
    },
    {
        "name": "EOFError",
        "category": "Input",
        "meaning": "Python expected input but reached the end of input.",
        "wrong": 'name = input("Enter name: ")\nprint(name)',
        "why": "This can happen in environments where keyboard input is not available.",
        "right": 'name = "Riya"\nprint(name)',
        "tip": "In Streamlit apps, use st.text_input instead of input().",
    },
    {
        "name": "KeyboardInterrupt",
        "category": "Program stopped by user",
        "meaning": "The user stopped the running program, often by pressing Ctrl+C.",
        "wrong": 'while True:\n    print("Running forever")',
        "why": "An infinite loop keeps running until manually interrupted.",
        "right": 'for i in range(3):\n    print("Running", i)',
        "tip": "Avoid while True unless you have a safe break condition.",
    },
    {
        "name": "MemoryError",
        "category": "Computer resources",
        "meaning": "Python needs more memory than the system can provide.",
        "wrong": 'huge_list = [0] * (10**12)',
        "why": "The list is too large for normal computer memory.",
        "right": 'small_list = [0] * 1000\nprint(len(small_list))',
        "tip": "For large data, process in chunks instead of loading everything at once.",
    },
    {
        "name": "OverflowError",
        "category": "Math",
        "meaning": "A number became too large for a specific operation.",
        "wrong": 'import math\nprint(math.exp(1000))',
        "why": "The exponential result is too large for floating-point representation.",
        "right": 'import math\nprint(math.exp(10))',
        "tip": "Very large calculations may need scaling or logarithms.",
    },
    {
        "name": "FloatingPointError",
        "category": "Math",
        "meaning": "A floating-point calculation failed under strict numeric settings.",
        "wrong": '# Rare in normal beginner code; appears in numerical libraries when strict checking is enabled.',
        "why": "Most beginners will not see this directly, but advanced numerical code may.",
        "right": 'value = 10.0 / 3.0\nprint(round(value, 2))',
        "tip": "Decimal calculations are approximations. Round results for reporting.",
    },
    {
        "name": "UnicodeDecodeError",
        "category": "Text and files",
        "meaning": "Python cannot read a file using the selected text encoding.",
        "wrong": 'pd.read_csv("sales.csv")  # may fail if encoding is unusual',
        "why": "The file may not be saved in UTF-8 encoding.",
        "right": 'pd.read_csv("sales.csv", encoding="latin1")',
        "tip": "Try encoding='latin1' or encoding='utf-8-sig' for messy CSV files.",
    },
    {
        "name": "UnicodeEncodeError",
        "category": "Text and files",
        "meaning": "Python cannot write a character using the selected text encoding.",
        "wrong": 'text = "₹ sales report"\ntext.encode("ascii")',
        "why": "ASCII cannot represent the rupee symbol.",
        "right": 'text = "₹ sales report"\nprint(text.encode("utf-8"))',
        "tip": "Use UTF-8 for modern text.",
    },
    {
        "name": "UnicodeError",
        "category": "Text and files",
        "meaning": "A general Unicode text conversion problem occurred.",
        "wrong": 'data = b"\\xff"\ndata.decode("utf-8")',
        "why": "The byte sequence is not valid UTF-8 text.",
        "right": 'data = b"hello"\nprint(data.decode("utf-8"))',
        "tip": "Encoding problems usually mean the file was saved in a different text format.",
    },
    {
        "name": "LookupError",
        "category": "Parent error category",
        "meaning": "A lookup failed. IndexError and KeyError are common child errors.",
        "wrong": 'sales = [100, 200]\nprint(sales[5])',
        "why": "A list lookup failed because the requested position is not available.",
        "right": 'sales = [100, 200]\nprint(sales[-1])',
        "tip": "If Python is looking something up, verify the position or label.",
    },
    {
        "name": "ArithmeticError",
        "category": "Parent error category",
        "meaning": "A general math error. ZeroDivisionError and OverflowError are child errors.",
        "wrong": 'profit_margin = profit / revenue  # may fail when revenue is zero',
        "why": "Math operations can fail when denominator is zero or number is too large.",
        "right": 'profit = 1000\nrevenue = 0\nmargin = profit / revenue if revenue else 0\nprint(margin)',
        "tip": "Check risky math values before calculating.",
    },
    {
        "name": "ConnectionError",
        "category": "Network",
        "meaning": "A network connection failed.",
        "wrong": '# Example: calling an API when internet/server is unavailable',
        "why": "The server may be down, internet may be unavailable, or the URL may be wrong.",
        "right": '# Retry later, check the URL, or handle the error with try/except.',
        "tip": "Network errors are often external to your code.",
    },
    {
        "name": "TimeoutError",
        "category": "Network and files",
        "meaning": "An operation took too long and was stopped.",
        "wrong": '# Example: a slow database/API request crosses the time limit',
        "why": "The system waited but did not receive a response in time.",
        "right": '# Increase timeout carefully or simplify the request.',
        "tip": "Timeouts mean wait-time was exceeded, not always that the logic is wrong.",
    },
    {
        "name": "ConnectionRefusedError",
        "category": "Network",
        "meaning": "The target computer actively refused the connection.",
        "wrong": '# Example: connecting to a local database that is not running',
        "why": "The service may be closed, blocked, or not started.",
        "right": '# Start the service, check host/port, then retry.',
        "tip": "For local apps, check whether the server is actually running.",
    },
    {
        "name": "ConnectionResetError",
        "category": "Network",
        "meaning": "The connection was unexpectedly closed by the other side.",
        "wrong": '# Example: downloading data and the remote server drops connection',
        "why": "The server or network interrupted the connection.",
        "right": '# Retry, use smaller requests, or handle the exception.',
        "tip": "Not every network error is caused by your Python logic.",
    },
    {
        "name": "BrokenPipeError",
        "category": "Network and streams",
        "meaning": "Python tried to write to a connection or pipe that is already closed.",
        "wrong": '# Example: writing output after the receiving process has stopped',
        "why": "The receiver closed before Python finished writing.",
        "right": '# Check whether the receiver is open before writing.',
        "tip": "This is common in pipelines, servers, and streaming data.",
    },
    {
        "name": "NotImplementedError",
        "category": "Design placeholder",
        "meaning": "A function or method is intentionally left unfinished.",
        "wrong": 'def calculate_risk_score(customer):\n    raise NotImplementedError("Will build later")\n\ncalculate_risk_score({})',
        "why": "The developer used this error to mark unfinished logic.",
        "right": 'def calculate_risk_score(customer):\n    return 0\n\nprint(calculate_risk_score({}))',
        "tip": "NotImplementedError usually means the feature is not coded yet.",
    },
    {
        "name": "SystemExit",
        "category": "Program exit",
        "meaning": "The program was asked to exit.",
        "wrong": 'import sys\nsys.exit("Stopping app")',
        "why": "sys.exit deliberately stops the program.",
        "right": 'print("Continue safely")',
        "tip": "Do not use sys.exit inside Streamlit teaching apps.",
    },
    {
        "name": "Pandas EmptyDataError",
        "category": "Pandas data files",
        "meaning": "Pandas tried to read a file but found no columns or data.",
        "wrong": 'pd.read_csv("empty_file.csv")',
        "why": "The file may be blank or not a valid CSV file.",
        "right": '# Open the file first and confirm it contains rows and columns.',
        "tip": "Always inspect the source file before blaming Pandas.",
    },
    {
        "name": "Pandas ParserError",
        "category": "Pandas data files",
        "meaning": "Pandas could not parse the file structure correctly.",
        "wrong": 'pd.read_csv("messy_file.csv")',
        "why": "The CSV may have irregular commas, quotes, or row lengths.",
        "right": 'pd.read_csv("messy_file.csv", on_bad_lines="skip")',
        "tip": "Messy files need cleaning decisions. Do not skip bad lines blindly in real projects.",
    },
]

ERROR_ATLAS = [
    ("BaseException", "Top-level parent of most exceptions. You rarely handle this directly."),
    ("Exception", "Main parent class for ordinary errors."),
    ("SyntaxError", "Python cannot understand the code grammar."),
    ("IndentationError", "Spacing at the beginning of a line is wrong."),
    ("TabError", "Tabs and spaces are mixed."),
    ("NameError", "A name is not defined."),
    ("UnboundLocalError", "A local variable is used before assignment."),
    ("TypeError", "Operation is applied to the wrong data type."),
    ("ValueError", "Right type, but unsuitable value."),
    ("LookupError", "Parent for lookup failures."),
    ("IndexError", "List/sequence position not found."),
    ("KeyError", "Dictionary key or DataFrame column not found."),
    ("AttributeError", "Object does not have the method or attribute used."),
    ("ImportError", "Import failed after finding package/module context."),
    ("ModuleNotFoundError", "Requested module is not installed or misspelled."),
    ("ArithmeticError", "Parent for mathematical operation errors."),
    ("ZeroDivisionError", "Division by zero."),
    ("OverflowError", "Number too large for operation."),
    ("FloatingPointError", "Floating-point calculation problem under strict settings."),
    ("AssertionError", "assert condition failed."),
    ("EOFError", "Input ended unexpectedly."),
    ("RuntimeError", "General runtime failure."),
    ("RecursionError", "Function calls itself too deeply."),
    ("StopIteration", "Iterator has no next item."),
    ("StopAsyncIteration", "Async iterator has no next item."),
    ("MemoryError", "Not enough memory."),
    ("BufferError", "Buffer-related operation failed."),
    ("ReferenceError", "Weak reference object no longer exists."),
    ("SystemError", "Internal interpreter-level problem."),
    ("SystemExit", "Program asked to exit."),
    ("KeyboardInterrupt", "User interrupted execution."),
    ("GeneratorExit", "Generator/coroutine is closing."),
    ("OSError", "Operating system/file/path problem."),
    ("FileNotFoundError", "File path does not exist."),
    ("PermissionError", "No permission to access file/folder."),
    ("IsADirectoryError", "Expected file but got folder."),
    ("NotADirectoryError", "Expected folder but got file in path."),
    ("FileExistsError", "Tried to create file/folder that already exists."),
    ("BlockingIOError", "Operation would block in non-blocking mode."),
    ("ChildProcessError", "Child process operation failed."),
    ("InterruptedError", "System call was interrupted."),
    ("ProcessLookupError", "Requested process does not exist."),
    ("TimeoutError", "Operation exceeded time limit."),
    ("ConnectionError", "Parent for connection failures."),
    ("BrokenPipeError", "Writing to a closed pipe/connection."),
    ("ConnectionAbortedError", "Connection aborted by software."),
    ("ConnectionRefusedError", "Connection refused by target."),
    ("ConnectionResetError", "Connection reset by peer."),
    ("UnicodeError", "Unicode text conversion problem."),
    ("UnicodeDecodeError", "Could not decode bytes into text."),
    ("UnicodeEncodeError", "Could not encode text into bytes."),
    ("UnicodeTranslateError", "Unicode translation failed."),
    ("NotImplementedError", "Feature/method intentionally not implemented."),
    ("Warning", "Parent for warning messages; warning is not always a crash."),
    ("UserWarning", "General warning raised by user/library code."),
    ("DeprecationWarning", "Feature may be removed in future."),
    ("FutureWarning", "Behavior may change in future."),
    ("RuntimeWarning", "Runtime warning that may need attention."),
]

QUIZ = [{'topic': 'Python mindset', 'question': 'What is the main purpose of Python in a BDA course?', 'options': ['To decorate slides', 'To write step-by-step instructions for data work', 'To replace all human decisions', 'To only build mobile apps'], 'answer': 'To write step-by-step instructions for data work', 'explanation': 'Python helps us give clear instructions for cleaning, analysing, and visualising data.'}, {'topic': 'Python mindset', 'question': 'What should a beginner do first after seeing an error message?', 'options': ['Delete the full program', 'Read the error name and line slowly', 'Restart the laptop immediately', 'Ignore it and continue'], 'answer': 'Read the error name and line slowly', 'explanation': 'The error name and line number are clues. Read them before changing code.'}, {'topic': 'Python mindset', 'question': 'Which statement best describes Python errors for beginners?', 'options': ['They are proof that coding is impossible', 'They are clues that help you fix code', 'They should always be hidden', 'They happen only to weak students'], 'answer': 'They are clues that help you fix code', 'explanation': 'Errors are normal. The goal is to understand and fix them step by step.'}, {'topic': 'Python mindset', 'question': 'Python is case-sensitive. What does that mean?', 'options': ['Python ignores capital letters', 'print and Print are treated differently', 'Only capital letters are allowed', 'Python works only in lowercase files'], 'answer': 'print and Print are treated differently', 'explanation': 'Python treats lowercase and uppercase letters as different symbols.'}, {'topic': 'First code', 'question': 'Which command correctly displays text on the screen?', 'options': ['show("Hello")', 'print("Hello")', 'display.text("Hello")', 'output "Hello"'], 'answer': 'print("Hello")', 'explanation': 'print() is the basic Python command for showing output.'}, {'topic': 'First code', 'question': 'What is wrong with this code: Print("Hello")?', 'options': ['Nothing is wrong', 'Python expects lowercase print', 'Quotes are not allowed', 'Hello must be a number'], 'answer': 'Python expects lowercase print', 'explanation': 'The built-in command is print(), not Print().'}, {'topic': 'First code', 'question': 'What is the role of quotation marks in print("Sales")?', 'options': ['They tell Python that Sales is text', 'They calculate sales', 'They create a chart', 'They import a library'], 'answer': 'They tell Python that Sales is text', 'explanation': 'Text values must be written inside quotes.'}, {'topic': 'First code', 'question': 'Which code will print the number 500?', 'options': ['print(500)', 'print 500', 'show(500)', '500.print()'], 'answer': 'print(500)', 'explanation': 'Numbers can be printed directly using print().'}, {'topic': 'First code', 'question': 'What does a comment start with in Python?', 'options': ['#', '//', '<!--', '**'], 'answer': '#', 'explanation': 'Python ignores text after # on that line. It is used for notes.'}, {'topic': 'First code', 'question': 'Which line is a valid Python comment?', 'options': ['# This calculates revenue', '// This calculates revenue', 'comment This calculates revenue', '<comment>Revenue</comment>'], 'answer': '# This calculates revenue', 'explanation': 'A Python comment starts with the hash symbol #.'}, {'topic': 'Variables', 'question': 'What is a variable?', 'options': ['A labelled box that stores a value', 'A fixed Python error', 'A type of chart', 'A folder on the desktop'], 'answer': 'A labelled box that stores a value', 'explanation': 'A variable name points to a stored value such as a number or text.'}, {'topic': 'Variables', 'question': 'Which is a valid variable name?', 'options': ['total_sales', 'total sales', '2sales', 'total-sales'], 'answer': 'total_sales', 'explanation': 'Variable names cannot contain spaces, cannot start with a number, and should avoid hyphens.'}, {'topic': 'Variables', 'question': 'Which variable name is invalid?', 'options': ['student_name', 'marks2', '2marks', 'total_profit'], 'answer': '2marks', 'explanation': 'A variable name cannot start with a number.'}, {'topic': 'Variables', 'question': 'What does this line do: price = 500?', 'options': ['Stores 500 in the variable price', 'Prints 500 automatically', 'Deletes price', 'Creates a chart'], 'answer': 'Stores 500 in the variable price', 'explanation': 'The equals sign assigns the value on the right to the name on the left.'}, {'topic': 'Variables', 'question': 'Which symbol assigns a value to a variable?', 'options': ['=', '==', ':', '->'], 'answer': '=', 'explanation': 'Single equals sign assigns a value. Double equals checks equality.'}, {'topic': 'Variables', 'question': 'What is the result of revenue = price * quantity?', 'options': ['It multiplies price and quantity', 'It divides price by quantity', 'It creates a text label', 'It imports pandas'], 'answer': 'It multiplies price and quantity', 'explanation': 'The * symbol is multiplication in Python.'}, {'topic': 'Variables', 'question': 'Which name is easiest to understand in business code?', 'options': ['x', 'a1', 'monthly_sales', 'tmp'], 'answer': 'monthly_sales', 'explanation': 'Meaningful names make code easier to read and debug.'}, {'topic': 'Variables', 'question': 'What happens if you use a variable before creating it?', 'options': ['NameError', 'IndexError', 'ZeroDivisionError', 'No error'], 'answer': 'NameError', 'explanation': 'Python does not know a name until it has been assigned a value.'}, {'topic': 'Variables', 'question': 'Which code correctly stores a student name?', 'options': ['student_name = "Riya"', 'student name = "Riya"', 'student-name = "Riya"', 'student_name :=: "Riya"'], 'answer': 'student_name = "Riya"', 'explanation': 'Use underscores instead of spaces in variable names.'}, {'topic': 'Variables', 'question': 'What is a good habit when naming variables?', 'options': ['Use clear names', 'Use random letters only', 'Use spaces in names', 'Use names that start with numbers'], 'answer': 'Use clear names', 'explanation': 'Clear variable names reduce confusion for you and others.'}, {'topic': 'Data types', 'question': 'Which value is a string?', 'options': ['"Goa"', '500', '45.5', 'True'], 'answer': '"Goa"', 'explanation': 'A string is text written inside quotes.'}, {'topic': 'Data types', 'question': 'Which value is an integer?', 'options': ['25', '25.5', '"25"', 'True'], 'answer': '25', 'explanation': 'An integer is a whole number without decimals.'}, {'topic': 'Data types', 'question': 'Which value is a float?', 'options': ['99.5', '99', '"99.5"', 'False'], 'answer': '99.5', 'explanation': 'A float is a number with a decimal point.'}, {'topic': 'Data types', 'question': 'Which value is a Boolean?', 'options': ['True', '"True"', '100', '0.5'], 'answer': 'True', 'explanation': 'Boolean values are True or False without quotes.'}, {'topic': 'Data types', 'question': 'What is the type of "500"?', 'options': ['String', 'Integer', 'Float', 'Boolean'], 'answer': 'String', 'explanation': 'Because 500 is inside quotes, Python treats it as text.'}, {'topic': 'Data types', 'question': 'Which function can convert "500" into an integer?', 'options': ['int()', 'str()', 'text()', 'bool.now()'], 'answer': 'int()', 'explanation': 'int("500") converts the text value into a whole number.'}, {'topic': 'Data types', 'question': 'Which function can convert 500 into text?', 'options': ['str()', 'int()', 'float()', 'list()'], 'answer': 'str()', 'explanation': 'str(500) converts the number into a string.'}, {'topic': 'Data types', 'question': 'What does type(price) help you check?', 'options': ['The data type of price', 'The color of price', 'The file size', 'The chart type'], 'answer': 'The data type of price', 'explanation': 'type() tells whether a value is string, integer, float, Boolean, etc.'}, {'topic': 'Data types', 'question': 'Why can "500" + 100 cause a TypeError?', 'options': ['Because text and number are being added directly', 'Because 100 is too large', 'Because plus sign is never allowed', 'Because print is missing'], 'answer': 'Because text and number are being added directly', 'explanation': 'Python does not automatically add a string and an integer.'}, {'topic': 'Data types', 'question': 'Which expression gives 0.1 as a discount rate?', 'options': ['10 / 100', '10 * 100', '"10%"', 'discount 10'], 'answer': '10 / 100', 'explanation': '10 percent as a decimal is 10 divided by 100, equal to 0.1.'}, {'topic': 'Strings', 'question': 'Which operation joins two strings?', 'options': ['+', '/', '**', '=='], 'answer': '+', 'explanation': 'The plus sign joins strings, also called concatenation.'}, {'topic': 'Strings', 'question': 'What does "Goa".upper() return?', 'options': ['"GOA"', '"goa"', '3', 'Error always'], 'answer': '"GOA"', 'explanation': 'upper() converts text to uppercase.'}, {'topic': 'Strings', 'question': 'What does "Goa".lower() return?', 'options': ['"goa"', '"GOA"', '"GoaGoa"', '0'], 'answer': '"goa"', 'explanation': 'lower() converts text to lowercase.'}, {'topic': 'Strings', 'question': 'Which method removes extra spaces from both sides of text?', 'options': ['strip()', 'clean()', 'remove_space()', 'cut()'], 'answer': 'strip()', 'explanation': 'strip() is commonly used to clean leading and trailing spaces.'}, {'topic': 'Strings', 'question': 'What is wrong with print("Hello)?', 'options': ['The closing quote is missing', 'print cannot show text', 'Hello must be a variable', 'Parentheses are not allowed'], 'answer': 'The closing quote is missing', 'explanation': 'Every opening quote must have a matching closing quote.'}, {'topic': 'Strings', 'question': 'Which code creates a formatted message using an f-string?', 'options': ['f"Revenue is {revenue}"', 'format Revenue revenue', '"Revenue is revenue"', 'f(Revenue is revenue)'], 'answer': 'f"Revenue is {revenue}"', 'explanation': 'An f-string lets Python insert variable values inside text.'}, {'topic': 'Strings', 'question': 'What does len("Python") return?', 'options': ['6', '5', '7', 'Python'], 'answer': '6', 'explanation': 'len() counts the number of characters in a string.'}, {'topic': 'Strings', 'question': 'Which expression checks whether name is exactly "Riya"?', 'options': ['name == "Riya"', 'name = "Riya"', 'name equals "Riya"', 'name := "Riya"'], 'answer': 'name == "Riya"', 'explanation': 'Double equals checks equality; single equals assigns a value.'}, {'topic': 'Strings', 'question': 'Which is best for storing a customer ID like C001?', 'options': ['String', 'Float', 'Boolean', 'Chart'], 'answer': 'String', 'explanation': 'IDs often contain letters or leading zeros, so strings are safer.'}, {'topic': 'Strings', 'question': 'What does "sales.csv" usually represent?', 'options': ['A text file name', 'A Python keyword', 'A Boolean value', 'A mathematical formula'], 'answer': 'A text file name', 'explanation': 'File names are written as strings when used in code.'}, {'topic': 'Lists', 'question': 'What is a list in Python?', 'options': ['A collection of values', 'Only one number', 'An error message', 'A password'], 'answer': 'A collection of values', 'explanation': 'A list stores multiple values in one variable.'}, {'topic': 'Lists', 'question': 'Which code creates a list of sales values?', 'options': ['sales = [100, 200, 300]', 'sales = 100, 200, 300 only', 'sales = {100:200:300}', 'sales = <100,200,300>'], 'answer': 'sales = [100, 200, 300]', 'explanation': 'Lists use square brackets.'}, {'topic': 'Lists', 'question': 'What is sales[0] for sales = [100, 200, 300]?', 'options': ['100', '200', '300', 'Error'], 'answer': '100', 'explanation': 'Python list indexing starts at 0.'}, {'topic': 'Lists', 'question': 'What is sales[-1] for sales = [100, 200, 300]?', 'options': ['300', '100', '200', 'Error'], 'answer': '300', 'explanation': 'Index -1 means the last item.'}, {'topic': 'Lists', 'question': 'What does sales.append(400) do?', 'options': ['Adds 400 to the list', 'Deletes 400', 'Sorts the list only', 'Creates a dictionary'], 'answer': 'Adds 400 to the list', 'explanation': 'append() adds a new item at the end of a list.'}, {'topic': 'Lists', 'question': 'What does len([10, 20, 30, 40]) return?', 'options': ['4', '3', '40', '100'], 'answer': '4', 'explanation': 'len() counts the number of items.'}, {'topic': 'Lists', 'question': 'Which function calculates the total of a list of numbers?', 'options': ['sum()', 'len()', 'type()', 'print()'], 'answer': 'sum()', 'explanation': 'sum([10, 20]) returns 30.'}, {'topic': 'Lists', 'question': 'Which error happens when you ask for a list position that does not exist?', 'options': ['IndexError', 'KeyError', 'NameError', 'ModuleNotFoundError'], 'answer': 'IndexError', 'explanation': 'IndexError means the requested position is outside the list range.'}, {'topic': 'Lists', 'question': 'For sales = [100, 200, 300], which index does not exist?', 'options': ['3', '0', '1', '2'], 'answer': '3', 'explanation': 'The valid indexes are 0, 1, and 2.'}, {'topic': 'Lists', 'question': 'Which code finds average sales for sales = [100, 200, 300]?', 'options': ['sum(sales) / len(sales)', 'len(sales) / sum(sales)', 'sales.average() always', 'average sales'], 'answer': 'sum(sales) / len(sales)', 'explanation': 'Average equals total divided by count.'}, {'topic': 'Dictionaries', 'question': 'What is a dictionary in Python?', 'options': ['Labelled information using key-value pairs', 'A list without order only', 'A chart type', 'A folder'], 'answer': 'Labelled information using key-value pairs', 'explanation': 'Dictionaries store values with labels called keys.'}, {'topic': 'Dictionaries', 'question': 'Which code creates a dictionary?', 'options': ['student = {"name": "Riya", "marks": 86}', 'student = ["name", "Riya"]', 'student = (name = Riya)', 'student = <name:Riya>'], 'answer': 'student = {"name": "Riya", "marks": 86}', 'explanation': 'Dictionaries use curly braces with key: value pairs.'}, {'topic': 'Dictionaries', 'question': 'How do you access the name from student = {"name": "Riya"}?', 'options': ['student["name"]', 'student[0]', 'student.name() always', 'name(student)'], 'answer': 'student["name"]', 'explanation': 'Use the key inside square brackets to retrieve the value.'}, {'topic': 'Dictionaries', 'question': 'Which error happens when a dictionary key is missing?', 'options': ['KeyError', 'IndexError', 'SyntaxError', 'IndentationError'], 'answer': 'KeyError', 'explanation': 'KeyError means the requested key does not exist.'}, {'topic': 'Dictionaries', 'question': 'Why can student["Name"] fail when the key is "name"?', 'options': ['Python is case-sensitive', 'Python cannot read dictionaries', 'Brackets are never allowed', 'The value is too large'], 'answer': 'Python is case-sensitive', 'explanation': 'Name and name are different keys to Python.'}, {'topic': 'Dictionaries', 'question': 'Which method safely gets a dictionary value without crashing if the key is missing?', 'options': ['get()', 'take()', 'safe()', 'fetch.now()'], 'answer': 'get()', 'explanation': 'dict.get(key) returns None or a default value instead of crashing.'}, {'topic': 'Dictionaries', 'question': 'Which dictionary best represents one product?', 'options': ['{"name": "Pen", "price": 10}', '["Pen", 10] only', '"Pen,10" only', 'price + product'], 'answer': '{"name": "Pen", "price": 10}', 'explanation': 'A dictionary is useful when labels make the meaning clear.'}, {'topic': 'Dictionaries', 'question': 'What does product.keys() show?', 'options': ['All labels in the dictionary', 'All charts', 'Only numeric values', 'The Python version'], 'answer': 'All labels in the dictionary', 'explanation': 'keys() shows dictionary keys such as name, price, and category.'}, {'topic': 'Dictionaries', 'question': 'What does product.values() show?', 'options': ['All stored values', 'Only keys', 'Only errors', 'Only strings'], 'answer': 'All stored values', 'explanation': 'values() shows the values stored against each key.'}, {'topic': 'Dictionaries', 'question': 'Which bracket pair is used for dictionaries?', 'options': ['{ }', '[ ]', '( )', '< >'], 'answer': '{ }', 'explanation': 'Dictionaries use curly braces.'}, {'topic': 'Conditions', 'question': 'What does if-else help Python do?', 'options': ['Make decisions', 'Store many files', 'Install libraries', 'Only create charts'], 'answer': 'Make decisions', 'explanation': 'if-else lets code choose different actions based on conditions.'}, {'topic': 'Conditions', 'question': 'Which symbol usually ends an if condition line?', 'options': [':', ';', ',', '.'], 'answer': ':', 'explanation': 'Python requires a colon after the if condition.'}, {'topic': 'Conditions', 'question': 'Which code checks whether sales is at least 50000?', 'options': ['if sales >= 50000:', 'if sales => 50000:', 'if sales = 50000:', 'if sales at least 50000'], 'answer': 'if sales >= 50000:', 'explanation': '>= means greater than or equal to.'}, {'topic': 'Conditions', 'question': 'Which operator checks equality?', 'options': ['==', '=', '>=', '!'], 'answer': '==', 'explanation': 'Double equals checks whether two values are equal.'}, {'topic': 'Conditions', 'question': 'What is the problem in this line: if sales > 50000', 'options': ['Missing colon', 'Missing list', 'Wrong variable always', 'Too many brackets'], 'answer': 'Missing colon', 'explanation': 'An if line must end with a colon.'}, {'topic': 'Conditions', 'question': 'What can wrong spacing inside if-else cause?', 'options': ['IndentationError', 'KeyError', 'ModuleNotFoundError', 'EOFError'], 'answer': 'IndentationError', 'explanation': 'Python uses indentation to know what belongs inside the if block.'}, {'topic': 'Conditions', 'question': 'Which condition flags low attendance below 75?', 'options': ['if attendance < 75:', 'if attendance > 75:', 'if attendance = low:', 'attendance below 75'], 'answer': 'if attendance < 75:', 'explanation': 'The less-than symbol checks whether attendance is below 75.'}, {'topic': 'Conditions', 'question': 'What does else mean?', 'options': ['Run this when the if condition is false', 'Repeat forever', 'Create a DataFrame', 'Import another file'], 'answer': 'Run this when the if condition is false', 'explanation': 'else is the alternative branch.'}, {'topic': 'Conditions', 'question': 'Which keyword checks another condition after if?', 'options': ['elif', 'elseif only', 'again', 'otherwise'], 'answer': 'elif', 'explanation': 'elif means else-if in Python.'}, {'topic': 'Conditions', 'question': 'Which business use is a good fit for if-else?', 'options': ['Classifying customer rating as good or poor', 'Changing laptop wallpaper', 'Naming a folder manually', 'Printing a fixed poem only'], 'answer': 'Classifying customer rating as good or poor', 'explanation': 'if-else is useful for rule-based decisions.'}, {'topic': 'Loops', 'question': 'What does a loop do?', 'options': ['Repeats work', 'Deletes all code', 'Imports Excel', 'Creates only errors'], 'answer': 'Repeats work', 'explanation': 'Loops automate repeated actions.'}, {'topic': 'Loops', 'question': 'Which code starts a for-loop correctly?', 'options': ['for item in items:', 'for item in items', 'loop item in items:', 'repeat items'], 'answer': 'for item in items:', 'explanation': 'A for-loop line needs for, in, and a colon.'}, {'topic': 'Loops', 'question': 'What is missing in this code: for value in sales', 'options': ['Colon', 'Dictionary', 'Pandas', 'Quotation mark always'], 'answer': 'Colon', 'explanation': 'The for-loop header must end with a colon.'}, {'topic': 'Loops', 'question': 'What does range(5) produce for a beginner loop?', 'options': ['0, 1, 2, 3, 4', '1, 2, 3, 4, 5', 'Only 5', 'Error always'], 'answer': '0, 1, 2, 3, 4', 'explanation': 'range(5) starts at 0 and stops before 5.'}, {'topic': 'Loops', 'question': 'Which loop is best for printing every item in a list?', 'options': ['for item in list_name:', 'if item in list_name:', 'def item list_name:', 'import item'], 'answer': 'for item in list_name:', 'explanation': 'A for-loop goes through each item one by one.'}, {'topic': 'Loops', 'question': 'What can happen if a while loop never becomes false?', 'options': ['Infinite loop', 'KeyError only', 'Pandas table', 'Correct score always'], 'answer': 'Infinite loop', 'explanation': 'A while loop must have a stopping condition.'}, {'topic': 'Loops', 'question': 'Which keyword stops a loop early?', 'options': ['break', 'stopnow', 'exitloop', 'finish'], 'answer': 'break', 'explanation': 'break exits the nearest loop.'}, {'topic': 'Loops', 'question': 'Which keyword skips to the next loop iteration?', 'options': ['continue', 'skipnow', 'passall', 'nextloop'], 'answer': 'continue', 'explanation': 'continue skips the remaining code in the current iteration.'}, {'topic': 'Loops', 'question': 'What does this loop do: for value in sales: print(value)?', 'options': ['Prints each sales value', 'Deletes sales', 'Calculates average automatically', 'Creates a dictionary'], 'answer': 'Prints each sales value', 'explanation': 'The print line runs once for every value in the sales list.'}, {'topic': 'Loops', 'question': 'Why are loops useful in analytics?', 'options': ['They repeat cleaning/calculation steps across many values', 'They remove the need for data', 'They prevent all errors automatically', 'They only change font size'], 'answer': 'They repeat cleaning/calculation steps across many values', 'explanation': 'Loops reduce manual repetitive work.'}, {'topic': 'Functions', 'question': 'What is a function in Python?', 'options': ['A reusable recipe', 'Only a chart', 'A file extension', 'An unavoidable error'], 'answer': 'A reusable recipe', 'explanation': 'A function stores logic that can be reused.'}, {'topic': 'Functions', 'question': 'Which keyword defines a function?', 'options': ['def', 'function', 'make', 'recipe'], 'answer': 'def', 'explanation': 'Python uses def to define a function.'}, {'topic': 'Functions', 'question': 'Which function header is correct?', 'options': ['def calculate_profit(revenue, cost):', 'define calculate_profit(revenue, cost)', 'def calculate_profit revenue cost:', 'function calculate_profit:'], 'answer': 'def calculate_profit(revenue, cost):', 'explanation': 'A function header uses def, a name, parentheses, and a colon.'}, {'topic': 'Functions', 'question': 'What does return do inside a function?', 'options': ['Sends a result back', 'Deletes the function', 'Imports pandas', 'Starts a loop'], 'answer': 'Sends a result back', 'explanation': 'return gives the function output back to the caller.'}, {'topic': 'Functions', 'question': 'What is a parameter?', 'options': ['An input name used by a function', 'Only an error type', 'A chart title', 'A file path'], 'answer': 'An input name used by a function', 'explanation': 'Parameters receive values when the function is called.'}, {'topic': 'Functions', 'question': 'What does calculate_profit(1000, 700) pass into the function?', 'options': ['Two input values', 'A chart only', 'A missing variable only', 'A file'], 'answer': 'Two input values', 'explanation': '1000 and 700 are arguments supplied to the function.'}, {'topic': 'Functions', 'question': 'Which error is likely if a function line has no colon?', 'options': ['SyntaxError', 'KeyError', 'IndexError', 'MemoryError'], 'answer': 'SyntaxError', 'explanation': 'Missing colon breaks Python grammar.'}, {'topic': 'Functions', 'question': 'Why should we use functions in business analytics code?', 'options': ['To reuse calculations like margin or discount', 'To make code longer unnecessarily', 'To remove all variables', 'To avoid learning Python basics'], 'answer': 'To reuse calculations like margin or discount', 'explanation': 'Functions avoid repeated code and make logic clearer.'}, {'topic': 'Functions', 'question': 'What is the output of a function called?', 'options': ['Return value', 'Import value', 'Loop name', 'Indentation'], 'answer': 'Return value', 'explanation': 'The value sent back by return is called the return value.'}, {'topic': 'Functions', 'question': 'What should a function name usually describe?', 'options': ['The task it performs', 'The laptop model', 'The error colour', 'The current date only'], 'answer': 'The task it performs', 'explanation': 'Names like calculate_revenue and classify_customer are easier to understand.'}, {'topic': 'Pandas', 'question': 'What is Pandas mainly used for?', 'options': ['Working with tables', 'Playing music', 'Editing videos', 'Creating passwords'], 'answer': 'Working with tables', 'explanation': 'Pandas helps analyse table-like data.'}, {'topic': 'Pandas', 'question': 'Which line imports Pandas using the common nickname?', 'options': ['import pandas as pd', 'open pandas', 'load pd from pandas', 'pandas.import()'], 'answer': 'import pandas as pd', 'explanation': 'pd is the standard short nickname for pandas.'}, {'topic': 'Pandas', 'question': 'What is a DataFrame similar to?', 'options': ['An Excel-like table', 'A keyboard', 'A browser tab', 'A paragraph only'], 'answer': 'An Excel-like table', 'explanation': 'A DataFrame has rows and columns like a spreadsheet.'}, {'topic': 'Pandas', 'question': 'Which code creates a DataFrame from a dictionary called data?', 'options': ['pd.DataFrame(data)', 'pd.Table(data)', 'DataFrame.make(data)', 'table(data)'], 'answer': 'pd.DataFrame(data)', 'explanation': 'pd.DataFrame() creates a table object.'}, {'topic': 'Pandas', 'question': 'What does df.head() show?', 'options': ['First few rows', 'Last few columns only', 'Only errors', 'Chart legend'], 'answer': 'First few rows', 'explanation': 'head() gives a quick preview of the table.'}, {'topic': 'Pandas', 'question': 'What does df.info() help check?', 'options': ['Column names, non-null counts, and data types', 'Only total profit', 'Only chart color', 'Python password'], 'answer': 'Column names, non-null counts, and data types', 'explanation': 'info() is useful for understanding table structure.'}, {'topic': 'Pandas', 'question': 'How do you select the Sales column from df?', 'options': ['df["Sales"]', 'df(Sales)', 'df.Sales() always', 'Sales[df]'], 'answer': 'df["Sales"]', 'explanation': 'Column names are commonly selected using square brackets and quotes.'}, {'topic': 'Pandas', 'question': 'Which code calculates average sales?', 'options': ['df["Sales"].mean()', 'df["Sales"].average_now()', 'mean(df, Sales) only', 'df.mean(Sales) always'], 'answer': 'df["Sales"].mean()', 'explanation': 'mean() calculates average for a numeric column.'}, {'topic': 'Pandas', 'question': 'Which code filters rows where Attendance is below 75?', 'options': ['df[df["Attendance"] < 75]', 'df["Attendance" < 75]', 'df.filter Attendance below 75', 'df(Attendance < 75)'], 'answer': 'df[df["Attendance"] < 75]', 'explanation': 'Boolean filtering keeps rows where the condition is True.'}, {'topic': 'Pandas', 'question': 'Which error happens when a DataFrame column name is wrong?', 'options': ['KeyError', 'ZeroDivisionError', 'SyntaxError always', 'KeyboardInterrupt'], 'answer': 'KeyError', 'explanation': 'A missing column is a missing key in the DataFrame.'}, {'topic': 'Pandas', 'question': 'What does df.describe() usually show?', 'options': ['Summary statistics for numeric columns', 'Only text cleaning', 'Only file names', 'Only plot colors'], 'answer': 'Summary statistics for numeric columns', 'explanation': 'describe() shows count, mean, standard deviation, min, quartiles, and max.'}, {'topic': 'Pandas', 'question': 'Which code creates a new Revenue column?', 'options': ['df["Revenue"] = df["Units"] * df["Price"]', 'df.Revenue := Units * Price always', 'Revenue = Units x Price', 'df.add Revenue'], 'answer': 'df["Revenue"] = df["Units"] * df["Price"]', 'explanation': 'New columns can be created by assigning to df["ColumnName"].'}, {'topic': 'Pandas', 'question': 'Which method sorts a DataFrame by Profit?', 'options': ['sort_values()', 'arrange_now()', 'order.table()', 'profit.sort.table'], 'answer': 'sort_values()', 'explanation': 'df.sort_values("Profit") sorts rows by the Profit column.'}, {'topic': 'Pandas', 'question': 'Which code reads a CSV file called sales.csv?', 'options': ['pd.read_csv("sales.csv")', 'pd.open_excel("sales.csv")', 'read.table.sales()', 'csv.import(pd)'], 'answer': 'pd.read_csv("sales.csv")', 'explanation': 'pd.read_csv() reads comma-separated files.'}, {'topic': 'Pandas', 'question': 'What does groupby help us do?', 'options': ['Summarise data by category', 'Change laptop settings', 'Create only text variables', 'Stop all errors'], 'answer': 'Summarise data by category', 'explanation': 'groupby is used for summaries such as sales by region or profit by product.'}, {'topic': 'Errors', 'question': 'What does SyntaxError usually mean?', 'options': ['Python grammar is broken', 'The file is too large only', 'Internet is disconnected only', 'The chart is colourful'], 'answer': 'Python grammar is broken', 'explanation': 'SyntaxError usually comes from missing punctuation, quotes, brackets, or invalid structure.'}, {'topic': 'Errors', 'question': 'What does NameError mean?', 'options': ['Python does not know the name used', 'A list index is too high', 'A dictionary key is missing only', 'A file is empty'], 'answer': 'Python does not know the name used', 'explanation': 'NameError often occurs when a variable is not defined or is misspelled.'}, {'topic': 'Errors', 'question': 'What does TypeError usually mean?', 'options': ['Wrong kind of data used in an operation', 'A file cannot be found only', 'A loop never stops only', 'A column has no chart'], 'answer': 'Wrong kind of data used in an operation', 'explanation': 'TypeError happens when an operation does not fit the data types.'}, {'topic': 'Errors', 'question': 'What does ValueError usually mean?', 'options': ['Right type, unsuitable value', 'Wrong indentation only', 'Missing module only', 'Keyboard stopped program'], 'answer': 'Right type, unsuitable value', 'explanation': 'Example: int("abc") has text type but cannot convert abc into a number.'}, {'topic': 'Errors', 'question': 'What does IndentationError mean?', 'options': ['Wrong spacing at the start of a line', 'Wrong file name only', 'Wrong chart type only', 'Too much revenue'], 'answer': 'Wrong spacing at the start of a line', 'explanation': 'Python uses spacing to understand blocks inside if, loops, and functions.'}, {'topic': 'Errors', 'question': 'What does ModuleNotFoundError mean?', 'options': ['Python cannot find the library/module', 'A dictionary key is missing', 'The list is empty only', 'The value is zero'], 'answer': 'Python cannot find the library/module', 'explanation': 'The package may not be installed or the module name may be misspelled.'}, {'topic': 'Errors', 'question': 'What does ZeroDivisionError mean?', 'options': ['Code tried to divide by zero', 'A variable name starts with zero', 'A string is empty only', 'A chart has no title'], 'answer': 'Code tried to divide by zero', 'explanation': 'Division by zero is undefined in mathematics and Python.'}, {'topic': 'Errors', 'question': 'What does AttributeError often mean?', 'options': ['The object does not have the method used', 'The file is not found only', 'There is no internet only', 'A number is too high only'], 'answer': 'The object does not have the method used', 'explanation': 'Example: using .mean() on a plain list may fail because lists do not have that method.'}, {'topic': 'Errors', 'question': 'What does FileNotFoundError mean?', 'options': ['Python cannot find the file path', 'A list index is missing', 'A string has capital letters', 'A loop is slow'], 'answer': 'Python cannot find the file path', 'explanation': 'Check folder, file name, and extension carefully.'}, {'topic': 'Errors', 'question': 'What does KeyError in Pandas usually mean?', 'options': ['The column name does not exist exactly', 'The code has no loops', 'The value is decimal', 'The figure is too large'], 'answer': 'The column name does not exist exactly', 'explanation': 'Column names must match exactly, including spaces and capital letters.'}, {'topic': 'Errors', 'question': 'Which error can happen with int("abc")?', 'options': ['ValueError', 'IndexError', 'KeyError', 'PermissionError'], 'answer': 'ValueError', 'explanation': 'abc is text that cannot be converted into a valid integer.'}, {'topic': 'Errors', 'question': 'Which error can happen with sales = [10,20]; sales[5]?', 'options': ['IndexError', 'NameError', 'SyntaxError', 'OSError'], 'answer': 'IndexError', 'explanation': 'Index 5 does not exist in a two-item list.'}, {'topic': 'Errors', 'question': 'Which error can happen with student = {"name": "Riya"}; student["marks"]?', 'options': ['KeyError', 'TypeError', 'FloatingPointError', 'SystemExit'], 'answer': 'KeyError', 'explanation': 'The key marks is not present in the dictionary.'}, {'topic': 'Errors', 'question': 'Which error can happen with print(total_sales) before total_sales is defined?', 'options': ['NameError', 'IndexError', 'KeyError', 'FileExistsError'], 'answer': 'NameError', 'explanation': 'Python does not know total_sales yet.'}, {'topic': 'Errors', 'question': 'Which error is most likely from missing a closing parenthesis?', 'options': ['SyntaxError', 'ZeroDivisionError', 'PermissionError', 'TimeoutError'], 'answer': 'SyntaxError', 'explanation': 'Missing brackets or punctuation break grammar.'}, {'topic': 'Errors', 'question': 'Which error is related to mixing tabs and spaces?', 'options': ['TabError', 'NameError', 'ValueError', 'UnicodeError'], 'answer': 'TabError', 'explanation': 'TabError is a specific indentation problem.'}, {'topic': 'Errors', 'question': 'Which warning means a feature may be removed in the future?', 'options': ['DeprecationWarning', 'NameError', 'IndexError', 'KeyError'], 'answer': 'DeprecationWarning', 'explanation': 'DeprecationWarning tells you that a feature may not be supported later.'}, {'topic': 'Errors', 'question': 'Which error means the user manually stopped the program, often with Ctrl+C?', 'options': ['KeyboardInterrupt', 'SyntaxError', 'ValueError', 'KeyError'], 'answer': 'KeyboardInterrupt', 'explanation': 'KeyboardInterrupt occurs when a running program is interrupted by the user.'}, {'topic': 'Errors', 'question': 'What is the safest debugging habit?', 'options': ['Fix one thing and run again', 'Change ten things at once', 'Never read the error', 'Delete the dataset'], 'answer': 'Fix one thing and run again', 'explanation': 'One change at a time helps you identify what fixed the issue.'}, {'topic': 'Errors', 'question': 'Which part of an error message is usually very useful?', 'options': ['Line number', 'Laptop brand', 'Wallpaper color', 'Mouse speed'], 'answer': 'Line number', 'explanation': 'The line number tells you where Python noticed the problem.'}, {'topic': 'Charts', 'question': 'Which chart is best for comparing sales across product categories?', 'options': ['Bar chart', 'Pie chart always', 'Scatter plot always', 'No chart'], 'answer': 'Bar chart', 'explanation': 'Bar charts are good for comparing categories.'}, {'topic': 'Charts', 'question': 'Which chart is best for showing sales trend across months?', 'options': ['Line chart', 'Pie chart', 'Box plot only', 'Histogram only'], 'answer': 'Line chart', 'explanation': 'Line charts are good for ordered time trends.'}, {'topic': 'Charts', 'question': 'Which chart is best for showing part-to-whole share with few categories?', 'options': ['Pie chart', 'Scatter plot', 'Line chart', 'Box plot'], 'answer': 'Pie chart', 'explanation': 'Pie charts are used when slices add to a meaningful total.'}, {'topic': 'Charts', 'question': 'Which chart is best for relationship between ad spend and revenue?', 'options': ['Scatter plot', 'Pie chart', 'Stacked text', 'Table only always'], 'answer': 'Scatter plot', 'explanation': 'Scatter plots show relationships between two numeric variables.'}, {'topic': 'Charts', 'question': 'Which chart shows distribution of one numeric variable?', 'options': ['Histogram', 'Pie chart', 'Line chart only', 'Waterfall chart'], 'answer': 'Histogram', 'explanation': 'Histograms show how numeric values are distributed into bins.'}, {'topic': 'Charts', 'question': 'Which chart helps compare median and spread across groups?', 'options': ['Box plot', 'Pie chart', 'Single number only', 'Donut chart'], 'answer': 'Box plot', 'explanation': 'Box plots show median, quartiles, spread, and outliers.'}, {'topic': 'Charts', 'question': 'Which chart is useful for a correlation-style matrix?', 'options': ['Heatmap', 'Pie chart', 'Gauge only', 'Radar only'], 'answer': 'Heatmap', 'explanation': 'Heatmaps use color intensity to show values across a grid.'}, {'topic': 'Charts', 'question': 'Which chart is useful for showing cumulative positive and negative changes?', 'options': ['Waterfall chart', 'Pie chart', 'Histogram', 'Scatter plot'], 'answer': 'Waterfall chart', 'explanation': 'Waterfall charts explain how a starting value changes into an ending value.'}, {'topic': 'Charts', 'question': 'Which chart combines bars and a cumulative percentage line for prioritisation?', 'options': ['Pareto chart', 'Donut chart', 'Box plot', 'Radar chart'], 'answer': 'Pareto chart', 'explanation': 'Pareto charts help identify the few categories causing most of the effect.'}, {'topic': 'Charts', 'question': 'Which chart is often used to compare multiple skills or dimensions on a circular scale?', 'options': ['Radar chart', 'Line chart only', 'Histogram', 'Waterfall chart'], 'answer': 'Radar chart', 'explanation': 'Radar charts can compare multiple dimensions for one or more entities.'}, {'topic': 'Charts', 'question': 'What should every business chart ideally have?', 'options': ['Clear title and readable labels', 'Only decoration', 'No labels', 'Random colours only'], 'answer': 'Clear title and readable labels', 'explanation': 'Charts should communicate quickly and clearly.'}, {'topic': 'Charts', 'question': 'Which chart is usually better than a pie chart when there are many categories?', 'options': ['Bar chart', 'No chart always', 'Scatter plot always', 'Emoji chart'], 'answer': 'Bar chart', 'explanation': 'Bar charts handle many categories more clearly than pies.'}, {'topic': 'Charts', 'question': 'What does plt.subplots() create in Matplotlib?', 'options': ['A figure and axes for plotting', 'A new DataFrame', 'A CSV file', 'A Python error always'], 'answer': 'A figure and axes for plotting', 'explanation': 'fig, ax = plt.subplots() is a common starting point for Matplotlib charts.'}, {'topic': 'Charts', 'question': 'What does st.pyplot(fig) do in Streamlit?', 'options': ['Displays a Matplotlib figure in the app', 'Reads a CSV file', 'Creates a variable', 'Deletes a chart'], 'answer': 'Displays a Matplotlib figure in the app', 'explanation': 'st.pyplot() shows Matplotlib figures inside Streamlit.'}, {'topic': 'Charts', 'question': 'Which chart should you use for a time-ordered monthly revenue series?', 'options': ['Line chart', 'Pie chart', 'Random bars without order', 'Box plot only'], 'answer': 'Line chart', 'explanation': 'Time order is naturally shown with a line chart.'}, {'topic': 'Business analytics', 'question': 'Revenue is usually calculated as which formula?', 'options': ['Units sold × Price', 'Cost ÷ Units', 'Profit + Discount only', 'Price - Attendance'], 'answer': 'Units sold × Price', 'explanation': 'Revenue is the money earned from selling units at a price.'}, {'topic': 'Business analytics', 'question': 'Profit is commonly calculated as which formula?', 'options': ['Revenue - Cost', 'Revenue + Cost always', 'Units ÷ Price', 'Attendance × Rating'], 'answer': 'Revenue - Cost', 'explanation': 'Profit is what remains after subtracting cost from revenue.'}, {'topic': 'Business analytics', 'question': 'Profit margin is commonly calculated as which formula?', 'options': ['Profit / Revenue × 100', 'Revenue / Profit × 100 always', 'Cost × Revenue', 'Units + Price'], 'answer': 'Profit / Revenue × 100', 'explanation': 'Profit margin measures profit as a percentage of revenue.'}, {'topic': 'Business analytics', 'question': 'Which metric helps evaluate marketing efficiency?', 'options': ['ROI', 'Student name', 'File path only', 'Indentation'], 'answer': 'ROI', 'explanation': 'ROI compares return against investment or spend.'}, {'topic': 'Business analytics', 'question': 'Which formula is a simple marketing ROI percentage?', 'options': ['(Revenue - Spend) / Spend * 100', 'Spend / Revenue only', 'Revenue + Spend', 'Clicks + Impressions'], 'answer': '(Revenue - Spend) / Spend * 100', 'explanation': 'This compares net gain with campaign spend.'}, {'topic': 'Business analytics', 'question': 'Which HR metric measures employees leaving the organisation?', 'options': ['Attrition rate', 'Revenue', 'Inventory turnover only', 'Ad spend'], 'answer': 'Attrition rate', 'explanation': 'Attrition rate measures employee exits relative to workforce size.'}, {'topic': 'Business analytics', 'question': 'Which healthcare metric can show average waiting time?', 'options': ['Mean of waiting-time values', 'Sum of doctor names', 'Product price', 'File extension'], 'answer': 'Mean of waiting-time values', 'explanation': 'Average waiting time is calculated using mean().'}, {'topic': 'Business analytics', 'question': 'Which sports analytics metric may compare player workload across days?', 'options': ['Training load', 'Customer ID', 'CSV encoding', 'Product category'], 'answer': 'Training load', 'explanation': 'Training load helps track effort and manage fatigue risk.'}, {'topic': 'Business analytics', 'question': 'Which operation finds the product with maximum profit in a DataFrame?', 'options': ['idxmax() on Profit column', 'upper() on Product column', 'strip() on all rows', 'read_csv() only'], 'answer': 'idxmax() on Profit column', 'explanation': 'idxmax() returns the row index where a numeric column is highest.'}, {'topic': 'Business analytics', 'question': 'Why should managers compare both revenue and profit?', 'options': ['High revenue may still have low profit', 'Revenue and profit are always identical', 'Profit is never useful', 'Charts cannot show profit'], 'answer': 'High revenue may still have low profit', 'explanation': 'A product can sell a lot but still have low margins.'}, {'topic': 'Business analytics', 'question': 'Which question is a good managerial insight?', 'options': ['Which action should we take based on the numbers?', 'How many brackets are in Python only?', 'What is the laptop colour?', 'Can we ignore all low values?'], 'answer': 'Which action should we take based on the numbers?', 'explanation': 'Analytics should support better decisions, not just calculations.'}, {'topic': 'Business analytics', 'question': 'Which column would help calculate store revenue?', 'options': ['Units_Sold and Price', 'Only Student_Name', 'Only Error_Type', 'Only City spelling'], 'answer': 'Units_Sold and Price', 'explanation': 'Revenue needs quantity sold and selling price.'}, {'topic': 'Business analytics', 'question': 'Which action is sensible if stock is below reorder point?', 'options': ['Place reorder or review supply plan', 'Delete the product name', 'Ignore inventory forever', 'Change Python theme'], 'answer': 'Place reorder or review supply plan', 'explanation': 'Reorder point logic supports inventory decisions.'}, {'topic': 'Business analytics', 'question': 'Which is a useful customer-service rule?', 'options': ['If rating < 3, flag for follow-up', 'If rating > 3, delete data', 'If rating exists, stop Python', 'If name is text, calculate profit'], 'answer': 'If rating < 3, flag for follow-up', 'explanation': 'Rules can help identify customers needing attention.'}, {'topic': 'Business analytics', 'question': 'Which statement is best after building a chart?', 'options': ['Write one clear managerial interpretation', 'Add random colours only', 'Avoid labels', 'Never discuss action'], 'answer': 'Write one clear managerial interpretation', 'explanation': 'A chart should lead to an insight or decision.'}]


def session_notes() -> str:
    return f"""{APP_NAME}
{COURSE_NAME}
Faculty: {FACULTY}
Generated on: {datetime.now().strftime('%d %B %Y, %I:%M %p')}

Core idea:
Python is best learnt by reading errors calmly and fixing them step by step.

Beginner mental models:
1. Python is a literal assistant.
2. A variable is a labelled box.
3. A string is text.
4. A list is like one Excel column.
5. A dictionary is labelled information.
6. If-else is decision-making.
7. A loop repeats boring work.
8. A function is a reusable recipe.
9. Pandas is Excel-like table handling in Python.
10. Error messages are clues, not insults.

Common error families:
- Grammar and spacing: SyntaxError, IndentationError, TabError.
- Names and variables: NameError, UnboundLocalError.
- Types and values: TypeError, ValueError.
- Collections and tables: IndexError, KeyError, AttributeError.
- Imports and libraries: ModuleNotFoundError, ImportError.
- Files and paths: FileNotFoundError, PermissionError, OSError, UnicodeDecodeError.
- Math and runtime: ZeroDivisionError, OverflowError, RecursionError, MemoryError, RuntimeError.
- Network/process cases: ConnectionError, TimeoutError, BrokenPipeError.

Practice promise:
Do not aim to write perfect code first. Aim to read, run, break, understand, and fix. The app also includes a 155-MCQ bank, 500 original LeetCode-style coding practice problems, 500 interview questions, business cases, charts, and click-to-reveal answer buttons.

{COPYRIGHT}
"""


# -----------------------------------------------------------------------------
# Pages
# -----------------------------------------------------------------------------
def page_home() -> None:
    hero()
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Learning style", "Error-first")
    col2.metric("Difficulty", "Zero to beginner")
    col3.metric("Examples", "Business + analytics")
    col4.metric("Goal", "Confidence")

    page_header("Welcome", "This app turns Python from a scary programming subject into a simple thinking tool for data, decisions, and analytics.")

    callout(
        "concept",
        "The promise of this app",
        "You do not need a computer science background. You only need curiosity, patience, and willingness to read errors slowly.",
    )

    grid_cards(
        [
            ("1. Learn by breaking", "Every module starts with a common wrong code example, because beginners remember mistakes better than definitions."),
            ("2. Learn by fixing", "Each error has a calm explanation and a click-to-reveal correct version."),
            ("3. Learn by business examples", "Sales, customers, attendance, profit, ratings, and dashboards are used instead of abstract examples."),
            ("4. Learn visually", "Block diagrams, concept maps, tables, charts, and mini dashboards help connect ideas."),
            ("5. Learn by doing", "Practice labs, mini projects, and quizzes are included in one place."),
            ("6. Learn for analytics", "The path moves from print statements to Pandas, DataFrames, filtering, and charts."),
        ]
    )

    st.markdown("### The learning flow")
    flow_diagram(
        [
            ("See wrong code", "Notice the mistake"),
            ("Read the error", "Find the clue"),
            ("Reveal fix", "Compare slowly"),
            ("Try example", "Change values"),
            ("Apply to data", "Use business logic"),
        ]
    )

    callout(
        "business",
        "Why this matters for PGDM-BDA",
        "A manager may not write production software every day, but a manager who understands code can ask sharper questions, audit analyses better, automate repetitive work, and communicate with analytics teams more effectively.",
    )

    st.download_button(
        "📥 Download one-page session summary",
        data=session_notes(),
        file_name="learn_python_easy_way_session_summary.txt",
        mime="text/plain",
        use_container_width=True,
    )


def page_python_thinking() -> None:
    page_header("Python Thinking Map", "Before syntax, understand how Python thinks: step-by-step, literally, and without assumptions.")

    st.markdown("### From human instruction to Python instruction")
    flow_diagram(
        [
            ("Human goal", "Analyse sales"),
            ("Break into steps", "Read → clean → calculate"),
            ("Write code", "Precise instructions"),
            ("Run code", "Python executes"),
            ("Read output/error", "Improve next step"),
        ]
    )

    col1, col2 = st.columns(2)
    with col1:
        callout(
            "concept",
            "Python is a literal assistant",
            "If you say exactly what you want, Python follows. If you miss a quote, colon, bracket, or spelling, Python stops and gives a clue.",
        )
        code_explain(
            """
            # Python does not guess. It follows exact instructions.
            print("Calculate average sales")
            """
        )
    with col2:
        callout(
            "business",
            "Programming is structured thinking",
            "For analytics, Python forces us to define data, logic, assumptions, and outputs clearly. This is useful for managers and researchers.",
        )
        st.markdown(
            """
            **Example: “Find weak branches” becomes:**
            1. What is a branch?
            2. What is weak performance?
            3. Which data column stores sales?
            4. What threshold should be used?
            5. What output should be shown?
            """
        )

    st.markdown("### Excel-to-Python bridge")
    table = pd.DataFrame(
        {
            "Excel idea": ["Cell", "Column", "Sheet", "Formula", "Filter", "Chart"],
            "Python idea": ["Variable value", "List / DataFrame column", "DataFrame", "Expression / function", "Condition", "Matplotlib / Streamlit chart"],
            "Simple memory hook": ["One value", "Many values", "Table", "Calculation", "Selection rule", "Visual story"],
        }
    )
    st.dataframe(table, use_container_width=True, hide_index=True)

    reveal_pair(
        "Beginner mistake: asking Python to understand vague English",
        """
        calculate average sales
        """,
        "Python does not understand ordinary English commands unless they are written as valid Python syntax.",
        """
        sales = [10000, 12000, 15000]
        average_sales = sum(sales) / len(sales)
        print(average_sales)
        """,
        "Translate business language into precise Python steps.",
    )


def page_start_zero() -> None:
    page_header("Start from Zero", "Your first Python ideas: print, comments, arithmetic, quotes, and why tiny symbols matter.")

    st.markdown("### 1. Show something on screen")
    code_explain('print("Hello, Python!")')
    callout("concept", "What this means", "print means: show this value on the screen. Text must be written inside quotes.")

    reveal_pair(
        "Wrong version: capital P",
        'Print("Hello, Python!")',
        "Python is case-sensitive. print and Print are not the same.",
        'print("Hello, Python!")',
        "In Python, spelling and letter case matter.",
    )

    reveal_pair(
        "Wrong version: missing closing quote",
        'print("Hello, Python!)',
        "The text starts with a quote but does not end with a quote. Python cannot know where the text ends.",
        'print("Hello, Python!")',
        "Quotes must travel in pairs.",
    )

    st.markdown("### 2. Comments: notes for humans")
    code_explain(
        """
        # This line is a comment. Python ignores it.
        # Comments help students and faculty understand code later.
        print("Python is useful for analytics")
        """
    )

    st.markdown("### 3. Python as a calculator")
    col1, col2 = st.columns(2)
    with col1:
        code_explain(
            """
            print(10 + 5)
            print(10 - 5)
            print(10 * 5)
            print(10 / 5)
            """
        )
    with col2:
        st.markdown(
            """
            | Symbol | Meaning |
            |---|---|
            | `+` | Add |
            | `-` | Subtract |
            | `*` | Multiply |
            | `/` | Divide |
            | `**` | Power |
            """
        )

    callout("activity", "Try it yourself", "Change the numbers and calculate discount, tax, profit, or percentage achievement.")


def page_variables_types() -> None:
    page_header("Variables and Data Types", "Variables are labelled boxes. Data types tell Python what kind of value is inside the box.")

    st.markdown("### Variable mental model")
    flow_diagram(
        [
            ("Label", "student_name"),
            ("Value", "Riya"),
            ("Type", "Text / string"),
            ("Use", "Print or analyse"),
        ]
    )

    code_explain(
        """
        student_name = "Riya"
        age = 22
        marks = 86.5
        is_present = True

        print(student_name)
        print(age)
        print(marks)
        print(is_present)
        """
    )

    st.markdown("### Core data types")
    df = pd.DataFrame(
        {
            "Type": ["String", "Integer", "Float", "Boolean"],
            "Simple meaning": ["Text", "Whole number", "Decimal number", "True or False"],
            "Example": ['"Laptop"', "55000", "4.5", "True"],
            "Business use": ["Product name", "Units sold", "Customer rating", "Available or not"],
        }
    )
    st.dataframe(df, use_container_width=True, hide_index=True)

    reveal_pair(
        "Wrong variable name: space inside name",
        'student name = "Riya"',
        "Variable names cannot contain spaces. Python thinks student and name are separate words.",
        'student_name = "Riya"',
        "Use underscore for readable variable names.",
    )

    reveal_pair(
        "Wrong variable name: starts with number",
        "2marks = 90",
        "Variable names cannot start with a number.",
        "marks2 = 90",
        "Start with a letter or underscore.",
    )

    reveal_pair(
        "Wrong calculation: number stored as text",
        """
        marks = "90"
        bonus = 5
        total = marks + bonus
        print(total)
        """,
        "The value 90 is inside quotes, so Python treats it as text. Text and number cannot be added directly.",
        """
        marks = "90"
        bonus = 5
        total = int(marks) + bonus
        print(total)
        """,
        "Quotes turn numbers into text. Convert when you need calculation.",
    )

    callout(
        "activity",
        "Student activity",
        "Create variables for product name, price, quantity sold, customer rating, and whether the product is available.",
    )


def page_strings_numbers() -> None:
    page_header("Strings, Numbers, and Booleans", "Most beginner confusion comes from not noticing whether something is text, number, or True/False.")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Business product example")
        code_explain(
            """
            product = "Laptop"
            price = 55000
            discount = 0.10
            in_stock = True

            final_price = price - (price * discount)
            print(final_price)
            """
        )
    with col2:
        callout(
            "concept",
            "What Python sees",
            "Laptop is text, 55000 is a whole number, 0.10 is a decimal number, and True is a Boolean decision value.",
        )
        st.markdown("### Useful conversions")
        code_explain(
            """
            int("500")      # text to whole number
            float("4.5")    # text to decimal number
            str(500)        # number to text
            """
        )

    reveal_pair(
        "Wrong calculation: price entered as text",
        """
        price = "55000"
        discount = 0.10
        final_price = price - (price * discount)
        print(final_price)
        """,
        "Python cannot apply a numerical discount to price because price is text.",
        """
        price = "55000"
        discount = 0.10
        final_price = int(price) - (int(price) * discount)
        print(final_price)
        """,
        "Before calculation, make sure the value is a number.",
    )

    st.markdown("### String formatting: making neat messages")
    code_explain(
        """
        product = "Laptop"
        final_price = 49500
        print(f"The final price of {product} is ₹{final_price}")
        """
    )
    callout("business", "Why this helps", "Analytics is not only calculation. It is also communicating the result clearly.")


def page_collections() -> None:
    page_header("Lists and Dictionaries", "Lists store multiple values. Dictionaries store labelled information. Together they prepare you for tables.")

    st.markdown("### Lists: like one Excel column")
    code_explain(
        """
        sales = [12000, 15000, 18000, 10000]

        print(sales[0])       # first item
        print(sum(sales))     # total sales
        print(len(sales))     # number of items
        print(sum(sales) / len(sales))  # average sales
        """
    )

    reveal_pair(
        "Wrong list position",
        """
        sales = [12000, 15000, 18000, 10000]
        print(sales[4])
        """,
        "There are four values, but their positions are 0, 1, 2, and 3. Position 4 does not exist.",
        """
        sales = [12000, 15000, 18000, 10000]
        print(sales[3])
        """,
        "For a list of 4 items, the last position is 3.",
    )

    st.markdown("### Dictionaries: labelled information")
    code_explain(
        """
        product = {
            "name": "Laptop",
            "price": 55000,
            "category": "Electronics",
            "rating": 4.5
        }

        print(product["name"])
        print(product["price"])
        """
    )

    reveal_pair(
        "Wrong dictionary key",
        """
        product = {"name": "Laptop", "price": 55000}
        print(product["Name"])
        """,
        "The key is 'name', not 'Name'. Python treats uppercase and lowercase as different.",
        """
        product = {"name": "Laptop", "price": 55000}
        print(product["name"])
        """,
        "Dictionary keys must match exactly.",
    )

    callout(
        "business",
        "Business connection",
        "A customer record, product record, employee record, or course record can all be represented as dictionaries before moving to a larger table.",
    )


def page_decisions_loops() -> None:
    page_header("Conditions and Loops", "Conditions help Python make decisions. Loops help Python repeat boring work.")

    st.markdown("### Conditions: if-else thinking")
    code_explain(
        """
        sales = 75000

        if sales >= 50000:
            print("Good performance")
        else:
            print("Needs improvement")
        """
    )

    reveal_pair(
        "Wrong condition: missing colon",
        """
        sales = 75000
        if sales >= 50000
            print("Good performance")
        """,
        "Python expects a colon after the if condition. The colon says: the decision block starts now.",
        """
        sales = 75000
        if sales >= 50000:
            print("Good performance")
        """,
        "After if, elif, else, for, while, and def, check the colon.",
    )

    reveal_pair(
        "Wrong condition: missing indentation",
        """
        sales = 75000
        if sales >= 50000:
        print("Good performance")
        """,
        "The print line belongs inside the if block, so it must be indented.",
        """
        sales = 75000
        if sales >= 50000:
            print("Good performance")
        """,
        "Indentation tells Python which lines belong together.",
    )

    st.markdown("### Loops: repeating tasks")
    code_explain(
        """
        branches = ["Goa", "Pune", "Mumbai"]

        for branch in branches:
            print(branch)
        """
    )

    col1, col2, col3 = st.columns(3)
    col1.info("Use conditions to flag low attendance.")
    col2.info("Use conditions to classify customer ratings.")
    col3.info("Use loops to process many branches or products.")

    reveal_pair(
        "Wrong loop: missing colon",
        """
        sales = [100, 200, 300]
        for value in sales
            print(value)
        """,
        "A for loop also needs a colon before the repeated block starts.",
        """
        sales = [100, 200, 300]
        for value in sales:
            print(value)
        """,
        "Loop line ends with colon. Repeated work is indented below it.",
    )


def page_functions() -> None:
    page_header("Functions", "A function is a reusable recipe. Write once, use many times.")

    st.markdown("### Function block diagram")
    flow_diagram(
        [
            ("Inputs", "price, discount"),
            ("Logic", "calculate final price"),
            ("Return", "answer"),
            ("Reuse", "many products"),
        ]
    )

    code_explain(
        """
        def calculate_discount(price, discount):
            final_price = price - (price * discount)
            return final_price

        print(calculate_discount(1000, 0.10))
        print(calculate_discount(5000, 0.20))
        """
    )

    reveal_pair(
        "Wrong function: missing colon",
        """
        def calculate_discount(price, discount)
            final_price = price - (price * discount)
            return final_price
        """,
        "The def line must end with a colon because a function block starts after it.",
        """
        def calculate_discount(price, discount):
            final_price = price - (price * discount)
            return final_price
        """,
        "Function definition starts with def and ends with colon.",
    )

    reveal_pair(
        "Wrong function: using result before return",
        """
        def calculate_profit(revenue, cost):
            profit = revenue - cost

        print(calculate_profit(100000, 70000))
        """,
        "The function calculates profit but does not return it, so Python returns None.",
        """
        def calculate_profit(revenue, cost):
            profit = revenue - cost
            return profit

        print(calculate_profit(100000, 70000))
        """,
        "If you want the answer back, use return.",
    )

    callout(
        "business",
        "Function examples for managers",
        "Functions can calculate profit, discount, customer score, attendance status, target achievement, loan EMI, or risk category.",
    )



def page_errors_library() -> None:
    page_header("Python Errors Master Library", "A wider, beginner-friendly catalogue of Python errors, grouped by what usually causes them.")

    callout(
        "concept",
        "How to read an error",
        "Read the last line first. It usually contains the error name. Then check the line number. Then compare the wrong line with the concept you learnt. Do not fix ten things together; fix one thing and run again.",
    )

    atlas_df = pd.DataFrame(ERROR_ATLAS, columns=["Error / Warning type", "Plain-English meaning"])
    st.markdown("### 1. Error atlas: names you may see in Python")
    st.dataframe(atlas_df, use_container_width=True, hide_index=True)

    st.markdown("### 2. Error family map")
    flow_diagram(
        [
            ("Grammar", "Syntax, quotes, brackets, colons"),
            ("Names", "Variables not created or misspelled"),
            ("Types", "Text vs number mismatch"),
            ("Collections", "Wrong list position or key"),
            ("Files", "Path, permission, encoding"),
            ("Runtime", "Memory, recursion, network, OS"),
        ]
    )

    st.markdown("### 3. Detailed wrong-code-first examples")
    categories = sorted({err.get("category", "Other") for err in ERROR_LIBRARY})
    selected_categories = st.multiselect(
        "Filter by category",
        categories,
        default=categories,
        help="Keep all selected for a full library, or select one family during class.",
    )
    search = st.text_input("Search an error name or keyword", placeholder="Example: KeyError, file, import, Unicode")

    filtered = []
    for err in ERROR_LIBRARY:
        text = " ".join(str(v) for v in err.values()).lower()
        if err.get("category", "Other") in selected_categories and search.lower() in text:
            filtered.append(err)

    st.caption(f"Showing {len(filtered)} detailed error examples out of {len(ERROR_LIBRARY)}.")

    for err in filtered:
        with st.expander(f"🧯 {err['name']} · {err.get('category', 'Error')} — {err['meaning']}"):
            reveal_pair(
                f"{err['name']} example",
                err["wrong"],
                err["why"],
                err["right"],
                err["tip"],
            )

    st.markdown("### 4. Error diagnosis checklist")
    checklist = pd.DataFrame(
        [
            ["SyntaxError", "Check quotes, brackets, commas, colon."],
            ["IndentationError", "Check spaces under if, for, def, while."],
            ["NameError", "Check whether the variable exists and spelling matches."],
            ["TypeError", "Check str, int, float, list, dict mismatch."],
            ["KeyError", "Print df.columns or dictionary.keys()."],
            ["IndexError", "Check len(list) and remember counting starts at 0."],
            ["File error", "Check folder, exact file name, extension, permission."],
            ["Import error", "Check package name and installation."],
            ["Pandas error", "Check column names, missing values, file format."],
        ],
        columns=["When you see", "First thing to check"],
    )
    st.dataframe(checklist, use_container_width=True, hide_index=True)


def page_fix_it_lab() -> None:
    page_header("Fix-It Lab", "Each card shows only the wrong code first. Think, identify the issue, then click to reveal the right option.")

    exercises = [
        (
            "Exercise 1: Print a welcome message",
            'print("Welcome to Python)',
            "The closing quote is missing.",
            'print("Welcome to Python")',
        ),
        (
            "Exercise 2: Add sales and bonus",
            'sales = "50000"\nbonus = 5000\nprint(sales + bonus)',
            "sales is text because it is inside quotes. Convert it to int before addition.",
            'sales = "50000"\nbonus = 5000\nprint(int(sales) + bonus)',
        ),
        (
            "Exercise 3: First list item",
            'products = ["Pen", "Bag", "Bottle"]\nprint(products[1])  # intended output: Pen',
            "Position 1 gives the second item. The first item is at position 0.",
            'products = ["Pen", "Bag", "Bottle"]\nprint(products[0])',
        ),
        (
            "Exercise 4: Dictionary key",
            'customer = {"name": "Aman", "rating": 4.1}\nprint(customer["ratings"])',
            "The key is rating, not ratings.",
            'customer = {"name": "Aman", "rating": 4.1}\nprint(customer["rating"])',
        ),
        (
            "Exercise 5: If condition",
            'attendance = 72\nif attendance < 75\n    print("Warning")',
            "The if line is missing a colon.",
            'attendance = 72\nif attendance < 75:\n    print("Warning")',
        ),
        (
            "Exercise 6: Loop indentation",
            'branches = ["Goa", "Pune"]\nfor branch in branches:\nprint(branch)',
            "The print line must be indented because it belongs inside the loop.",
            'branches = ["Goa", "Pune"]\nfor branch in branches:\n    print(branch)',
        ),
        (
            "Exercise 7: Function return",
            'def average(a, b):\n    result = (a + b) / 2\n\nprint(average(10, 20))',
            "The function calculates result but does not return it.",
            'def average(a, b):\n    result = (a + b) / 2\n    return result\n\nprint(average(10, 20))',
        ),
        (
            "Exercise 8: Import pandas",
            'import panda as pd',
            "The library name is pandas, not panda.",
            'import pandas as pd',
        ),
        (
            "Exercise 9: DataFrame column name",
            'df = pd.DataFrame({"Sales": [100, 200]})\nprint(df["sales"].mean())',
            "The column is Sales with capital S. Python needs the exact column name.",
            'df = pd.DataFrame({"Sales": [100, 200]})\nprint(df["Sales"].mean())',
        ),
        (
            "Exercise 10: Avoid division by zero",
            'revenue = 10000\ncustomers = 0\nprint(revenue / customers)',
            "You cannot divide by zero. Check before division.",
            'revenue = 10000\ncustomers = 0\nif customers > 0:\n    print(revenue / customers)\nelse:\n    print("No customers available")',
        ),
        (
            "Exercise 11: Boolean spelling",
            'is_available = true\nprint(is_available)',
            "Python Boolean values are True and False with capital first letter.",
            'is_available = True\nprint(is_available)',
        ),
        (
            "Exercise 12: Append to list",
            'sales = [100, 200]\nsales.add(300)\nprint(sales)',
            "Lists use append(), not add().",
            'sales = [100, 200]\nsales.append(300)\nprint(sales)',
        ),
    ]

    for title, wrong, why, right in exercises:
        reveal_pair(title, wrong, why, right, "Run the corrected version and then change one value to test your understanding.")


def page_pandas() -> None:
    page_header("Pandas and Small Data Tables", "Pandas is Python’s Excel-like tool for reading, cleaning, filtering, and analysing tables.")

    callout("concept", "What is a DataFrame?", "A DataFrame is a table in Python. It has rows and columns, just like an Excel sheet.")

    data = {
        "Student": ["Riya", "Aman", "Neha", "Kabir", "Isha"],
        "Marks": [82, 76, 91, 68, 88],
        "Attendance": [88, 72, 95, 64, 81],
        "Section": ["A", "B", "A", "B", "A"],
    }
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("### Code that creates this table")
    code_explain(
        """
        import pandas as pd

        data = {
            "Student": ["Riya", "Aman", "Neha", "Kabir", "Isha"],
            "Marks": [82, 76, 91, 68, 88],
            "Attendance": [88, 72, 95, 64, 81],
            "Section": ["A", "B", "A", "B", "A"]
        }

        df = pd.DataFrame(data)
        print(df)
        """
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Average marks", f"{df['Marks'].mean():.1f}")
    c2.metric("Highest marks", int(df["Marks"].max()))
    c3.metric("Low attendance cases", int((df["Attendance"] < 75).sum()))

    st.markdown("### Common table operations")
    operations = pd.DataFrame(
        {
            "Task": ["Show first rows", "Average marks", "Highest attendance", "Filter low attendance", "Group by section"],
            "Code": ["df.head()", 'df["Marks"].mean()', 'df["Attendance"].max()', 'df[df["Attendance"] < 75]', 'df.groupby("Section")["Marks"].mean()'],
            "Meaning": ["Preview table", "Calculate average", "Find maximum", "Select rows using condition", "Compare groups"],
        }
    )
    st.dataframe(operations, use_container_width=True, hide_index=True)

    with st.expander("✅ Click to reveal filtered low-attendance students"):
        st.dataframe(df[df["Attendance"] < 75], use_container_width=True, hide_index=True)
        code_explain('df[df["Attendance"] < 75]')

    reveal_pair(
        "Wrong Pandas column name",
        """
        import pandas as pd
        df = pd.DataFrame({"Marks": [82, 76, 91]})
        print(df["marks"].mean())
        """,
        "The column is named Marks with capital M. Python does not automatically correct column names.",
        """
        import pandas as pd
        df = pd.DataFrame({"Marks": [82, 76, 91]})
        print(df["Marks"].mean())
        """,
        "Column names are case-sensitive.",
    )



def page_charts() -> None:
    page_header("Visual Charts Masterclass", "Learn the most useful chart types for business analytics with examples, code, and when to use each chart.")

    callout(
        "concept",
        "Chart selection rule",
        "Use bar charts for comparison, line charts for trends, pie/donut only for simple share-of-total, scatter/bubble for relationships, histogram/boxplot for distribution, heatmap for patterns, and waterfall for contribution to change.",
    )

    monthly = pd.DataFrame(
        {
            "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"],
            "Sales": [120000, 145000, 132000, 160000, 175000, 190000, 205000, 198000],
            "Profit": [24000, 31000, 26000, 36000, 41000, 45000, 51000, 47000],
            "Cost": [96000, 114000, 106000, 124000, 134000, 145000, 154000, 151000],
        }
    )
    products = pd.DataFrame(
        {
            "Product": ["Notebook", "Pen", "Bag", "Bottle", "Calculator", "Marker", "Folder"],
            "Units": [120, 300, 45, 80, 25, 180, 95],
            "Revenue": [6000, 3000, 31500, 20000, 12500, 5400, 4750],
            "Profit": [2400, 1500, 9000, 8000, 3750, 1800, 1900],
        }
    )
    customers = pd.DataFrame(
        {
            "Customer": [f"C{i}" for i in range(1, 16)],
            "Age": [21, 24, 28, 32, 36, 41, 46, 52, 26, 39, 44, 50, 29, 34, 48],
            "Ad_Spend": [8, 12, 15, 19, 22, 27, 31, 35, 14, 24, 30, 34, 18, 21, 33],
            "Revenue": [40, 52, 59, 74, 82, 93, 105, 113, 56, 86, 99, 111, 68, 79, 108],
            "Satisfaction": [3.1, 3.5, 3.7, 3.9, 4.1, 4.2, 4.4, 4.5, 3.6, 4.0, 4.3, 4.5, 3.8, 4.1, 4.4],
        }
    )
    departments = pd.DataFrame(
        {
            "Department": ["Sales", "Marketing", "Operations", "Analytics", "HR"],
            "Workload": [72, 64, 81, 76, 58],
            "Satisfaction": [68, 71, 62, 79, 74],
            "Attrition_Risk": [22, 18, 31, 14, 16],
        }
    )
    heat = pd.DataFrame(
        {
            "Mon": [64, 72, 85, 91],
            "Tue": [70, 75, 88, 96],
            "Wed": [68, 82, 90, 94],
            "Thu": [74, 79, 87, 99],
            "Fri": [80, 83, 92, 102],
        },
        index=["Morning", "Noon", "Evening", "Night"],
    )

    chart_type = st.selectbox(
        "Choose a chart type",
        [
            "Bar chart - product revenue comparison",
            "Horizontal bar chart - ranked products",
            "Grouped bar chart - revenue vs profit",
            "Stacked bar chart - monthly sales components",
            "Line chart - monthly trend",
            "Area chart - cumulative sales story",
            "Pie chart - revenue share",
            "Donut chart - profit share",
            "Scatter chart - ad spend vs revenue",
            "Bubble chart - ad spend, revenue, satisfaction",
            "Histogram - customer age distribution",
            "Box plot - revenue spread",
            "Heatmap - demand by time and day",
            "Waterfall chart - profit bridge",
            "Pareto chart - revenue concentration",
            "Radar chart - department profile",
        ],
    )

    st.markdown("### Sample data used")
    with st.expander("View datasets used for charts"):
        st.write("Monthly table")
        st.dataframe(monthly, use_container_width=True, hide_index=True)
        st.write("Product table")
        st.dataframe(products, use_container_width=True, hide_index=True)
        st.write("Customer table")
        st.dataframe(customers, use_container_width=True, hide_index=True)

    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    explanation = ""
    code = ""
    insight = ""

    if chart_type == "Bar chart - product revenue comparison":
        ax.bar(products["Product"], products["Revenue"])
        ax.set_title("Revenue by Product")
        ax.set_xlabel("Product")
        ax.set_ylabel("Revenue")
        explanation = "Use a bar chart when categories are separate and you want to compare size clearly."
        insight = "Bag contributes the highest revenue, so it deserves close inventory and margin monitoring."
        code = '''fig, ax = plt.subplots()
ax.bar(products["Product"], products["Revenue"])
ax.set_title("Revenue by Product")
st.pyplot(fig)'''
    elif chart_type == "Horizontal bar chart - ranked products":
        ranked = products.sort_values("Revenue")
        ax.barh(ranked["Product"], ranked["Revenue"])
        ax.set_title("Ranked Product Revenue")
        ax.set_xlabel("Revenue")
        explanation = "Use a horizontal bar chart when labels are long or ranking is important."
        insight = "The top products are clear without rotating labels."
        code = '''ranked = products.sort_values("Revenue")
ax.barh(ranked["Product"], ranked["Revenue"])'''
    elif chart_type == "Grouped bar chart - revenue vs profit":
        x = range(len(products))
        width = 0.38
        ax.bar([i - width/2 for i in x], products["Revenue"], width, label="Revenue")
        ax.bar([i + width/2 for i in x], products["Profit"], width, label="Profit")
        ax.set_xticks(list(x))
        ax.set_xticklabels(products["Product"], rotation=20)
        ax.set_title("Revenue vs Profit by Product")
        ax.legend()
        explanation = "Use grouped bars when comparing two measures for the same categories."
        insight = "High revenue does not automatically mean high profit; compare both before decisions."
        code = '''x = range(len(products))
ax.bar([i-0.19 for i in x], products["Revenue"], 0.38, label="Revenue")
ax.bar([i+0.19 for i in x], products["Profit"], 0.38, label="Profit")
ax.legend()'''
    elif chart_type == "Stacked bar chart - monthly sales components":
        ax.bar(monthly["Month"], monthly["Cost"], label="Cost")
        ax.bar(monthly["Month"], monthly["Profit"], bottom=monthly["Cost"], label="Profit")
        ax.set_title("Sales Split into Cost and Profit")
        ax.set_ylabel("Amount")
        ax.legend()
        explanation = "Use stacked bars when the total is made of meaningful parts."
        insight = "The manager can see whether growing sales are driven by cost or profit."
        code = '''ax.bar(monthly["Month"], monthly["Cost"], label="Cost")
ax.bar(monthly["Month"], monthly["Profit"], bottom=monthly["Cost"], label="Profit")
ax.legend()'''
    elif chart_type == "Line chart - monthly trend":
        ax.plot(monthly["Month"], monthly["Sales"], marker="o", label="Sales")
        ax.plot(monthly["Month"], monthly["Profit"], marker="o", label="Profit")
        ax.set_title("Monthly Sales and Profit Trend")
        ax.set_ylabel("Amount")
        ax.legend()
        explanation = "Use a line chart when order matters, especially time."
        insight = "Sales rise until July and slightly soften in August; investigate seasonality or stock issues."
        code = '''ax.plot(monthly["Month"], monthly["Sales"], marker="o")
ax.plot(monthly["Month"], monthly["Profit"], marker="o")'''
    elif chart_type == "Area chart - cumulative sales story":
        cumulative = monthly["Sales"].cumsum()
        ax.fill_between(monthly["Month"], cumulative, alpha=0.35)
        ax.plot(monthly["Month"], cumulative, marker="o")
        ax.set_title("Cumulative Sales")
        ax.set_ylabel("Cumulative sales")
        explanation = "Use area charts to show accumulation or volume over time."
        insight = "Cumulative sales steadily increase; the slope shows months with faster contribution."
        code = '''cumulative = monthly["Sales"].cumsum()
ax.fill_between(monthly["Month"], cumulative, alpha=0.35)
ax.plot(monthly["Month"], cumulative, marker="o")'''
    elif chart_type == "Pie chart - revenue share":
        ax.pie(products["Revenue"], labels=products["Product"], autopct="%1.1f%%", startangle=90)
        ax.set_title("Revenue Share by Product")
        explanation = "Use pie charts only when categories form parts of one total and there are few slices."
        insight = "Bag dominates revenue share; do not overuse pie charts when exact ranking is needed."
        code = '''ax.pie(products["Revenue"], labels=products["Product"], autopct="%1.1f%%")'''
    elif chart_type == "Donut chart - profit share":
        wedges, texts, autotexts = ax.pie(products["Profit"], labels=products["Product"], autopct="%1.1f%%", startangle=90)
        centre = plt.Circle((0, 0), 0.55, fc="white")
        ax.add_artist(centre)
        ax.set_title("Profit Share by Product")
        explanation = "A donut chart is a pie chart with a center hole. Use it for simple share-of-total stories."
        insight = "Bag and Bottle together contribute a large part of profit."
        code = '''ax.pie(products["Profit"], labels=products["Product"], autopct="%1.1f%%")
centre = plt.Circle((0,0), 0.55, fc="white")
ax.add_artist(centre)'''
    elif chart_type == "Scatter chart - ad spend vs revenue":
        ax.scatter(customers["Ad_Spend"], customers["Revenue"])
        ax.set_title("Ad Spend vs Revenue")
        ax.set_xlabel("Ad spend")
        ax.set_ylabel("Revenue")
        explanation = "Use scatter charts to check relationship between two numeric variables."
        insight = "Revenue tends to rise with ad spend, but the manager should check marginal return."
        code = '''ax.scatter(customers["Ad_Spend"], customers["Revenue"])
ax.set_xlabel("Ad spend")
ax.set_ylabel("Revenue")'''
    elif chart_type == "Bubble chart - ad spend, revenue, satisfaction":
        sizes = customers["Satisfaction"] * 80
        ax.scatter(customers["Ad_Spend"], customers["Revenue"], s=sizes, alpha=0.55)
        ax.set_title("Ad Spend, Revenue, and Satisfaction")
        ax.set_xlabel("Ad spend")
        ax.set_ylabel("Revenue")
        explanation = "Use bubble charts when a third variable adds useful context. Do not overuse it for beginners."
        insight = "Larger bubbles at higher revenue indicate better satisfaction among higher-value customers."
        code = '''sizes = customers["Satisfaction"] * 80
ax.scatter(customers["Ad_Spend"], customers["Revenue"], s=sizes, alpha=0.55)'''
    elif chart_type == "Histogram - customer age distribution":
        ax.hist(customers["Age"], bins=6, edgecolor="white")
        ax.set_title("Customer Age Distribution")
        ax.set_xlabel("Age")
        ax.set_ylabel("Count")
        explanation = "Use histograms to see distribution of one numeric variable."
        insight = "Most customers are spread across young to middle-age groups; segmentation may be useful."
        code = '''ax.hist(customers["Age"], bins=6, edgecolor="white")'''
    elif chart_type == "Box plot - revenue spread":
        ax.boxplot(customers["Revenue"], vert=True, labels=["Revenue"])
        ax.set_title("Revenue Spread")
        ax.set_ylabel("Revenue")
        explanation = "Use box plots to view median, spread, and possible outliers."
        insight = "The spread helps decide whether average revenue alone is misleading."
        code = '''ax.boxplot(customers["Revenue"], labels=["Revenue"])'''
    elif chart_type == "Heatmap - demand by time and day":
        image = ax.imshow(heat.values, aspect="auto")
        ax.set_xticks(range(len(heat.columns)))
        ax.set_xticklabels(heat.columns)
        ax.set_yticks(range(len(heat.index)))
        ax.set_yticklabels(heat.index)
        ax.set_title("Demand Heatmap")
        for i in range(heat.shape[0]):
            for j in range(heat.shape[1]):
                ax.text(j, i, str(heat.iloc[i, j]), ha="center", va="center", fontsize=9)
        fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
        explanation = "Use heatmaps to find patterns across two dimensions such as day and time."
        insight = "Friday night shows highest demand, useful for staffing and inventory planning."
        code = '''image = ax.imshow(heat.values, aspect="auto")
ax.set_xticklabels(heat.columns)
ax.set_yticklabels(heat.index)'''
    elif chart_type == "Waterfall chart - profit bridge":
        labels = ["Base", "Price gain", "Volume gain", "Cost increase", "Final"]
        values = [30000, 8000, 6000, -5000, 39000]
        cumulative = [0]
        for v in values[:-1]:
            cumulative.append(cumulative[-1] + v)
        ax.bar(labels[:-1], values[:-1], bottom=cumulative[:-1])
        ax.bar(labels[-1], values[-1])
        ax.axhline(0, linewidth=0.8)
        ax.set_title("Profit Waterfall")
        explanation = "Use waterfall charts to explain how positive and negative drivers move a metric."
        insight = "Profit improved because price and volume gains exceeded cost increase."
        code = '''labels = ["Base", "Price gain", "Volume gain", "Cost increase", "Final"]
values = [30000, 8000, 6000, -5000, 39000]
# Plot bars to show contribution to final profit.'''
    elif chart_type == "Pareto chart - revenue concentration":
        ranked = products.sort_values("Revenue", ascending=False).reset_index(drop=True)
        ranked["Cum_%"] = ranked["Revenue"].cumsum() / ranked["Revenue"].sum() * 100
        ax.bar(ranked["Product"], ranked["Revenue"])
        ax2 = ax.twinx()
        ax2.plot(ranked["Product"], ranked["Cum_%"], marker="o")
        ax.set_title("Pareto Chart: Revenue Concentration")
        ax.set_ylabel("Revenue")
        ax2.set_ylabel("Cumulative %")
        explanation = "Use Pareto charts to see whether a few categories contribute most of the result."
        insight = "A small number of products drive most revenue; focus decisions on the vital few."
        code = '''ranked = products.sort_values("Revenue", ascending=False)
ranked["Cum_%"] = ranked["Revenue"].cumsum() / ranked["Revenue"].sum() * 100
ax.bar(ranked["Product"], ranked["Revenue"])
ax2 = ax.twinx()
ax2.plot(ranked["Product"], ranked["Cum_%"], marker="o")'''
    elif chart_type == "Radar chart - department profile":
        plt.close(fig)
        labels = ["Workload", "Satisfaction", "Attrition_Risk"]
        row = departments.loc[departments["Department"] == "Analytics", labels].iloc[0].tolist()
        values = row + row[:1]
        angles = [n / float(len(labels)) * 2 * 3.14159 for n in range(len(labels))]
        angles += angles[:1]
        fig = plt.figure(figsize=(7.5, 5.2))
        ax = plt.subplot(111, polar=True)
        ax.plot(angles, values, linewidth=2)
        ax.fill(angles, values, alpha=0.20)
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(labels)
        ax.set_title("Analytics Department Profile")
        explanation = "Use radar charts for compact profile comparison across a few metrics. Avoid too many variables."
        insight = "Analytics has high satisfaction and workload but lower attrition risk in this sample."
        code = '''labels = ["Workload", "Satisfaction", "Attrition_Risk"]
values = departments.loc[departments["Department"] == "Analytics", labels].iloc[0].tolist()
# Convert values into polar coordinates and plot.'''

    st.pyplot(fig)
    callout("concept", "When to use this chart", explanation)
    callout("business", "Managerial insight", insight)
    with st.expander("✅ Click to reveal Python chart code"):
        code_explain(code)

    st.markdown("### Chart choice cheat sheet")
    cheat = pd.DataFrame(
        [
            ["Compare categories", "Bar / horizontal bar", "Which product has highest revenue?"],
            ["Compare two measures by category", "Grouped bar", "Revenue vs profit by product"],
            ["Show parts of a total over categories", "Stacked bar", "Cost + profit = sales"],
            ["Show trend over time", "Line", "Monthly sales trend"],
            ["Show accumulation", "Area", "Cumulative sales"],
            ["Show share of total", "Pie / donut", "Revenue share by segment"],
            ["Show relationship", "Scatter", "Ad spend vs revenue"],
            ["Show relationship with third variable", "Bubble", "Ad spend, revenue, satisfaction"],
            ["Show distribution", "Histogram", "Customer age distribution"],
            ["Show spread/outliers", "Box plot", "Revenue variability"],
            ["Show two-dimensional pattern", "Heatmap", "Demand by day and time"],
            ["Explain contribution to change", "Waterfall", "Profit bridge"],
            ["Show concentration", "Pareto", "Top products driving revenue"],
            ["Show profile across few metrics", "Radar", "Department scorecard"],
        ],
        columns=["Question", "Best chart", "Example"],
    )
    st.dataframe(cheat, use_container_width=True, hide_index=True)

    reveal_pair(
        "Wrong chart code: wrong column name",
        '''fig, ax = plt.subplots()
ax.bar(products["product"], products["Revenue"])
st.pyplot(fig)''',
        "The column is Product with capital P, not product.",
        '''fig, ax = plt.subplots()
ax.bar(products["Product"], products["Revenue"])
st.pyplot(fig)''',
        "Chart errors often come from wrong column names. Print df.columns first.",
    )



def page_business_cases() -> None:
    page_header("Business Cases with Detailed Solutions", "Practice Python like a manager: read the problem, build the table, calculate metrics, visualize, and write the decision.")

    callout(
        "concept",
        "Case-solving pattern",
        "Every analytics case follows the same simple flow: define the question → create/read data → clean columns → calculate new metrics → summarize → visualize → write a managerial decision.",
    )

    case = st.selectbox(
        "Choose a business case",
        [
            "Retail: product profitability and inventory priority",
            "Marketing: campaign ROI and conversion quality",
            "HR: attrition risk flagging",
            "Finance: loan eligibility and risk banding",
            "Healthcare: OPD waiting time analysis",
            "Sports: player workload and injury-risk signal",
            "Operations: reorder level and stockout risk",
        ],
    )

    def solution_block(problem, tasks, df, code, insights, chart_kind):
        callout("business", "Business problem", problem)
        st.markdown("### Tasks")
        for i, task in enumerate(tasks, 1):
            st.write(f"{i}. {task}")
        st.markdown("### Dataset")
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.markdown("### Step-by-step solution output")
        c1, c2, c3 = st.columns(3)
        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        if numeric_cols:
            c1.metric("Rows", len(df))
            c2.metric("Numeric columns", len(numeric_cols))
            c3.metric("Total numeric values", len(df) * len(numeric_cols))
        st.markdown("### Visual answer")
        fig, ax = plt.subplots(figsize=(9, 4.8))
        chart_kind(ax, df)
        st.pyplot(fig)
        st.markdown("### Managerial interpretation")
        for item in insights:
            callout("fix", "Decision insight", item)
        with st.expander("✅ Click to reveal full Python solution code"):
            code_explain(code)

    if case == "Retail: product profitability and inventory priority":
        df = pd.DataFrame({
            "Product": ["Notebook", "Pen", "Bag", "Bottle", "Calculator", "Marker"],
            "Units_Sold": [120, 300, 45, 80, 25, 180],
            "Price": [50, 10, 700, 250, 500, 30],
            "Cost": [30, 5, 500, 150, 350, 20],
            "Stock_Left": [40, 60, 8, 20, 5, 30],
        })
        df["Revenue"] = df["Units_Sold"] * df["Price"]
        df["Profit"] = df["Units_Sold"] * (df["Price"] - df["Cost"])
        df["Margin_%"] = (df["Profit"] / df["Revenue"] * 100).round(1)
        df["Reorder_Flag"] = df["Stock_Left"].apply(lambda x: "Reorder" if x < 10 else "OK")
        solution_block(
            "A campus store wants to know which products deserve inventory attention. High units alone are not enough; the manager needs revenue, profit, margin, and reorder signal.",
            ["Calculate revenue", "Calculate profit", "Calculate margin percentage", "Flag products with low stock", "Identify inventory priority"],
            df,
            '''import pandas as pd

df = pd.DataFrame(data)
df["Revenue"] = df["Units_Sold"] * df["Price"]
df["Profit"] = df["Units_Sold"] * (df["Price"] - df["Cost"])
df["Margin_%"] = (df["Profit"] / df["Revenue"] * 100).round(1)
df["Reorder_Flag"] = df["Stock_Left"].apply(lambda x: "Reorder" if x < 10 else "OK")
print(df.sort_values("Profit", ascending=False))''',
            [
                "Bag is high-value and high-profit; even with lower units, it deserves management attention.",
                "Calculator has low stock and good margin, so stockout risk should be checked.",
                "Pen has high volume but low absolute profit, so it should not be judged only by units sold.",
            ],
            lambda ax, d: (d.sort_values("Profit").plot(kind="barh", x="Product", y="Profit", ax=ax, legend=False), ax.set_title("Profit by Product")),
        )

    elif case == "Marketing: campaign ROI and conversion quality":
        df = pd.DataFrame({
            "Channel": ["Instagram", "Google Ads", "LinkedIn", "Email", "YouTube"],
            "Spend": [45000, 70000, 55000, 15000, 60000],
            "Leads": [620, 780, 260, 410, 530],
            "Conversions": [72, 96, 45, 58, 70],
            "Revenue": [180000, 260000, 210000, 95000, 225000],
        })
        df["CPL"] = (df["Spend"] / df["Leads"]).round(1)
        df["Conversion_Rate_%"] = (df["Conversions"] / df["Leads"] * 100).round(1)
        df["ROI_%"] = ((df["Revenue"] - df["Spend"]) / df["Spend"] * 100).round(1)
        solution_block(
            "A manager must decide where to increase next month’s marketing budget. Leads alone can mislead; ROI and conversion rate are needed.",
            ["Calculate cost per lead", "Calculate conversion rate", "Calculate ROI", "Recommend budget shift"],
            df,
            '''df["CPL"] = (df["Spend"] / df["Leads"]).round(1)
df["Conversion_Rate_%"] = (df["Conversions"] / df["Leads"] * 100).round(1)
df["ROI_%"] = ((df["Revenue"] - df["Spend"]) / df["Spend"] * 100).round(1)
print(df.sort_values("ROI_%", ascending=False))''',
            [
                "Email has low spend and strong ROI; it may be underfunded.",
                "Google Ads brings high revenue but must be judged against spend.",
                "LinkedIn has fewer leads but a better conversion profile, useful for premium audiences.",
            ],
            lambda ax, d: (d.sort_values("ROI_%").plot(kind="barh", x="Channel", y="ROI_%", ax=ax, legend=False), ax.set_title("Marketing ROI by Channel")),
        )

    elif case == "HR: attrition risk flagging":
        df = pd.DataFrame({
            "Employee": ["E01", "E02", "E03", "E04", "E05", "E06"],
            "Workload": [82, 65, 91, 74, 88, 58],
            "Satisfaction": [3.2, 4.1, 2.8, 3.7, 3.0, 4.4],
            "Tenure_Years": [1.2, 3.5, 0.8, 2.1, 1.0, 4.2],
            "Absence_Days": [8, 2, 11, 4, 9, 1],
        })
        df["Risk_Score"] = (df["Workload"] * 0.4 + (5 - df["Satisfaction"]) * 15 + df["Absence_Days"] * 2 - df["Tenure_Years"] * 2).round(1)
        df["Risk_Band"] = pd.cut(df["Risk_Score"], bins=[0, 45, 60, 100], labels=["Low", "Medium", "High"])
        solution_block(
            "HR wants an early signal for attrition risk. This is not a final prediction model; it is a simple rule-based dashboard for discussion.",
            ["Create risk score", "Create low/medium/high band", "Find employees needing manager check-in", "Avoid blaming employees; use this for support"],
            df,
            '''df["Risk_Score"] = (
    df["Workload"] * 0.4
    + (5 - df["Satisfaction"]) * 15
    + df["Absence_Days"] * 2
    - df["Tenure_Years"] * 2
).round(1)
df["Risk_Band"] = pd.cut(df["Risk_Score"], bins=[0,45,60,100], labels=["Low","Medium","High"])
print(df.sort_values("Risk_Score", ascending=False))''',
            [
                "E03 and E05 require supportive check-ins due to high workload, low satisfaction, or absences.",
                "Risk scoring should trigger conversation, not punishment.",
                "The rule should be validated with domain knowledge before real use.",
            ],
            lambda ax, d: (ax.scatter(d["Workload"], d["Satisfaction"], s=d["Risk_Score"]*8, alpha=0.55), ax.set_xlabel("Workload"), ax.set_ylabel("Satisfaction"), ax.set_title("Workload vs Satisfaction with Risk Size")),
        )

    elif case == "Finance: loan eligibility and risk banding":
        df = pd.DataFrame({
            "Applicant": ["A01", "A02", "A03", "A04", "A05"],
            "Income": [65000, 42000, 90000, 38000, 72000],
            "Existing_EMI": [12000, 15000, 18000, 9000, 26000],
            "Requested_EMI": [18000, 14000, 22000, 12000, 24000],
            "Credit_Score": [760, 680, 810, 640, 705],
        })
        df["Total_EMI"] = df["Existing_EMI"] + df["Requested_EMI"]
        df["FOIR_%"] = (df["Total_EMI"] / df["Income"] * 100).round(1)
        df["Decision"] = df.apply(lambda r: "Approve" if r["FOIR_%"] <= 50 and r["Credit_Score"] >= 700 else "Review/Reject", axis=1)
        solution_block(
            "A loan officer needs a transparent first-level screening rule using income, EMI burden, and credit score.",
            ["Calculate total EMI", "Calculate FOIR percentage", "Apply eligibility rule", "Explain decision transparently"],
            df,
            '''df["Total_EMI"] = df["Existing_EMI"] + df["Requested_EMI"]
df["FOIR_%"] = (df["Total_EMI"] / df["Income"] * 100).round(1)
df["Decision"] = df.apply(lambda r: "Approve" if r["FOIR_%"] <= 50 and r["Credit_Score"] >= 700 else "Review/Reject", axis=1)
print(df)''',
            [
                "Applicants with FOIR above 50% should not be automatically approved.",
                "A high credit score helps, but repayment capacity must still be checked.",
                "Rules are explainable, but final decisions may require policy and compliance review.",
            ],
            lambda ax, d: (ax.scatter(d["FOIR_%"], d["Credit_Score"]), ax.axvline(50, linestyle="--"), ax.axhline(700, linestyle="--"), ax.set_xlabel("FOIR %"), ax.set_ylabel("Credit score"), ax.set_title("Loan Screening Map")),
        )

    elif case == "Healthcare: OPD waiting time analysis":
        df = pd.DataFrame({
            "Department": ["General", "Ortho", "Cardiology", "Dermatology", "ENT", "Pediatrics"],
            "Patients": [120, 80, 65, 95, 70, 110],
            "Avg_Wait_Min": [38, 52, 71, 29, 44, 35],
            "Doctors": [4, 2, 2, 3, 2, 4],
        })
        df["Patients_per_Doctor"] = (df["Patients"] / df["Doctors"]).round(1)
        df["Wait_Risk"] = df["Avg_Wait_Min"].apply(lambda x: "High" if x > 50 else "Manageable")
        solution_block(
            "A hospital manager wants to identify departments where patient waiting time may harm experience.",
            ["Calculate patients per doctor", "Flag high waiting departments", "Prioritize operational improvement", "Suggest staffing or appointment changes"],
            df,
            '''df["Patients_per_Doctor"] = (df["Patients"] / df["Doctors"]).round(1)
df["Wait_Risk"] = df["Avg_Wait_Min"].apply(lambda x: "High" if x > 50 else "Manageable")
print(df.sort_values("Avg_Wait_Min", ascending=False))''',
            [
                "Cardiology has the highest average wait and should be reviewed first.",
                "Ortho also needs attention because patients per doctor is high.",
                "Operational action may include appointment staggering, triage, or temporary staffing.",
            ],
            lambda ax, d: (d.sort_values("Avg_Wait_Min").plot(kind="barh", x="Department", y="Avg_Wait_Min", ax=ax, legend=False), ax.set_title("Average OPD Wait Time")),
        )

    elif case == "Sports: player workload and injury-risk signal":
        df = pd.DataFrame({
            "Player": ["P1", "P2", "P3", "P4", "P5", "P6"],
            "Acute_Load": [420, 560, 610, 390, 700, 480],
            "Chronic_Load": [500, 520, 480, 410, 500, 530],
            "Sleep_Hours": [7.2, 6.1, 5.8, 7.5, 5.5, 6.8],
        })
        df["ACWR"] = (df["Acute_Load"] / df["Chronic_Load"]).round(2)
        df["Risk_Flag"] = df.apply(lambda r: "High" if r["ACWR"] > 1.25 or r["Sleep_Hours"] < 6 else "OK", axis=1)
        solution_block(
            "A sports analyst wants a simple monitoring table to identify athletes whose workload or sleep pattern needs attention.",
            ["Calculate ACWR", "Flag ACWR above 1.25", "Flag sleep below 6 hours", "Recommend recovery discussion"],
            df,
            '''df["ACWR"] = (df["Acute_Load"] / df["Chronic_Load"]).round(2)
df["Risk_Flag"] = df.apply(lambda r: "High" if r["ACWR"] > 1.25 or r["Sleep_Hours"] < 6 else "OK", axis=1)
print(df)''',
            [
                "P3 and P5 need attention because load has spiked and sleep is low.",
                "This is not a medical diagnosis; it is a decision-support signal.",
                "The next step is to combine this with coach notes and physiotherapist input.",
            ],
            lambda ax, d: (ax.scatter(d["ACWR"], d["Sleep_Hours"], s=160), ax.axvline(1.25, linestyle="--"), ax.axhline(6, linestyle="--"), ax.set_xlabel("ACWR"), ax.set_ylabel("Sleep hours"), ax.set_title("Workload and Sleep Risk Map")),
        )

    elif case == "Operations: reorder level and stockout risk":
        df = pd.DataFrame({
            "SKU": ["S1", "S2", "S3", "S4", "S5", "S6"],
            "Current_Stock": [40, 18, 75, 9, 24, 12],
            "Daily_Demand": [5, 4, 8, 3, 6, 2],
            "Lead_Time_Days": [5, 7, 4, 6, 5, 8],
            "Safety_Stock": [10, 8, 15, 6, 12, 5],
        })
        df["Reorder_Point"] = df["Daily_Demand"] * df["Lead_Time_Days"] + df["Safety_Stock"]
        df["Stockout_Risk"] = df.apply(lambda r: "Reorder Now" if r["Current_Stock"] <= r["Reorder_Point"] else "OK", axis=1)
        solution_block(
            "An operations manager wants to know which SKUs should be reordered before stockout occurs.",
            ["Calculate reorder point", "Compare current stock with reorder point", "Flag reorder now", "Prioritize high-demand SKUs"],
            df,
            '''df["Reorder_Point"] = df["Daily_Demand"] * df["Lead_Time_Days"] + df["Safety_Stock"]
df["Stockout_Risk"] = df.apply(lambda r: "Reorder Now" if r["Current_Stock"] <= r["Reorder_Point"] else "OK", axis=1)
print(df.sort_values("Reorder_Point", ascending=False))''',
            [
                "S2, S4, S5, and S6 are at or below reorder point and need action.",
                "S3 has high demand but enough current stock in this snapshot.",
                "Reorder logic converts inventory decisions from guesswork to repeatable rules.",
            ],
            lambda ax, d: (d.set_index("SKU")[["Current_Stock", "Reorder_Point"]].plot(kind="bar", ax=ax), ax.set_title("Current Stock vs Reorder Point"), ax.tick_params(axis="x", rotation=0)),
        )

    st.markdown("### Universal solution template")
    with st.expander("✅ Click to reveal reusable case-solving code skeleton"):
        code_explain('''import pandas as pd
import matplotlib.pyplot as plt

# 1. Create or read data
df = pd.DataFrame(data)

# 2. Understand data
print(df.head())
print(df.info())

# 3. Create useful columns
df["New_Metric"] = df["Column_A"] / df["Column_B"]

# 4. Summarize
print(df.describe())

# 5. Visualize
fig, ax = plt.subplots()
df.plot(kind="bar", x="Category", y="New_Metric", ax=ax)
plt.show()

# 6. Write managerial insight
# What changed? Why does it matter? What should the manager do next?''')


def page_project() -> None:
    page_header("Mini Project: Store Sales Analytics", "Change product values, watch the table update, read the chart, and write a managerial insight.")

    callout(
        "concept",
        "Project goal",
        "Analyse a small store by calculating revenue, profit, best-selling product, and most profitable product.",
    )

    base = pd.DataFrame(
        {
            "Product": ["Notebook", "Pen", "Bag", "Bottle", "Calculator"],
            "Units_Sold": [120, 300, 45, 80, 25],
            "Price": [50, 10, 700, 250, 500],
            "Cost": [30, 5, 500, 150, 350],
        }
    )

    st.markdown("### Adjust values")
    col_a, col_b, col_c = st.columns(3)
    multiplier = col_a.slider("Demand multiplier", 0.5, 2.0, 1.0, 0.1)
    price_change = col_b.slider("Price change %", -30, 30, 0, 5)
    cost_change = col_c.slider("Cost change %", -30, 30, 0, 5)

    df = base.copy()
    df["Units_Sold"] = (df["Units_Sold"] * multiplier).round().astype(int)
    df["Price"] = (df["Price"] * (1 + price_change / 100)).round(2)
    df["Cost"] = (df["Cost"] * (1 + cost_change / 100)).round(2)
    df["Revenue"] = df["Units_Sold"] * df["Price"]
    df["Profit"] = df["Units_Sold"] * (df["Price"] - df["Cost"])
    df["Profit_Margin_%"] = (df["Profit"] / df["Revenue"] * 100).round(2)

    st.dataframe(df, use_container_width=True, hide_index=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total revenue", f"₹{df['Revenue'].sum():,.0f}")
    c2.metric("Total profit", f"₹{df['Profit'].sum():,.0f}")
    c3.metric("Best-selling", df.loc[df["Units_Sold"].idxmax(), "Product"])
    c4.metric("Most profitable", df.loc[df["Profit"].idxmax(), "Product"])

    st.markdown("### Revenue and profit chart")
    plot_df = df.set_index("Product")[["Revenue", "Profit"]]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    plot_df.plot(kind="bar", ax=ax)
    ax.set_title("Revenue and Profit by Product")
    ax.set_xlabel("Product")
    ax.set_ylabel("Amount")
    ax.tick_params(axis="x", rotation=0)
    st.pyplot(fig)

    with st.expander("✅ Click to reveal the full beginner project code"):
        code_explain(
            """
            import pandas as pd

            data = {
                "Product": ["Notebook", "Pen", "Bag", "Bottle", "Calculator"],
                "Units_Sold": [120, 300, 45, 80, 25],
                "Price": [50, 10, 700, 250, 500],
                "Cost": [30, 5, 500, 150, 350]
            }

            df = pd.DataFrame(data)
            df["Revenue"] = df["Units_Sold"] * df["Price"]
            df["Profit"] = df["Units_Sold"] * (df["Price"] - df["Cost"])

            total_revenue = df["Revenue"].sum()
            total_profit = df["Profit"].sum()
            best_selling_product = df.loc[df["Units_Sold"].idxmax(), "Product"]
            most_profitable_product = df.loc[df["Profit"].idxmax(), "Product"]

            print(df)
            print(total_revenue)
            print(total_profit)
            print(best_selling_product)
            print(most_profitable_product)
            """
        )

    insight = st.text_area(
        "Write one managerial insight from this table",
        placeholder="Example: Pen has high volume but Bag may contribute more profit per unit. The manager should compare volume and margin before deciding inventory priorities.",
    )
    if insight:
        callout("fix", "Your insight has been captured", insight)


def page_quiz_revision() -> None:
    page_header("Quiz and Revision", "100+ MCQs with no auto-selected options. Think first, choose only when ready, then click to reveal the answer.")

    total_questions = len(QUIZ)
    topics = sorted({q["topic"] for q in QUIZ})

    col_a, col_b, col_c = st.columns(3)
    col_a.metric("MCQ bank", f"{total_questions} questions")
    col_b.metric("Topics", len(topics))
    col_c.metric("Answer style", "Click to reveal")

    callout(
        "concept",
        "How this quiz works",
        "No option is selected automatically. First read the question, then deliberately select an option. Use the reveal button only after thinking.",
    )

    with st.container(border=True):
        left, right = st.columns([2, 1])
        selected_topics = left.multiselect(
            "Filter by topic",
            topics,
            default=topics,
            help="Keep all topics selected for the full 100+ question bank, or filter for focused practice.",
        )
        show_mode = right.radio(
            "Display mode",
            ["Show all filtered questions", "Show first 25", "Show first 50"],
            index=0,
            help="Use first 25 or 50 for quick classroom revision.",
        )

    filtered = [q for q in QUIZ if q["topic"] in selected_topics]
    if show_mode == "Show first 25":
        displayed = filtered[:25]
    elif show_mode == "Show first 50":
        displayed = filtered[:50]
    else:
        displayed = filtered

    st.markdown(f"### Displaying {len(displayed)} of {total_questions} MCQs")

    answered_count = 0
    correct_count = 0
    topic_attempts: dict[str, list[int]] = {}

    for display_idx, q in enumerate(displayed, start=1):
        original_idx = QUIZ.index(q) + 1
        answer_key = f"mcq_answer_{original_idx}"
        reveal_key = f"mcq_reveal_{original_idx}"

        with st.container(border=True):
            st.caption(f"Topic: {q['topic']} | Question {original_idx} of {total_questions}")
            st.markdown(f"**Q{display_idx}. {q['question']}**")
            selected = st.radio(
                "Choose one option",
                q["options"],
                index=None,
                key=answer_key,
                label_visibility="collapsed",
            )

            if selected is not None:
                answered_count += 1
                is_correct = selected == q["answer"]
                correct_count += int(is_correct)
                topic_attempts.setdefault(q["topic"], []).append(int(is_correct))

            if st.button(f"✅ Reveal answer for Q{display_idx}", key=f"reveal_button_{original_idx}"):
                st.session_state[reveal_key] = True

            if st.session_state.get(reveal_key, False):
                if selected is None:
                    st.warning("No option selected yet. You can still read the answer, but try selecting first during practice.")
                elif selected == q["answer"]:
                    st.success(f"Correct. Right answer: {q['answer']}")
                else:
                    st.error(f"Not quite. You selected: {selected}")
                    st.success(f"Right answer: {q['answer']}")
                st.info(q["explanation"])

    st.markdown("### Score dashboard")
    sc1, sc2, sc3 = st.columns(3)
    sc1.metric("Answered", f"{answered_count}/{len(displayed)}")
    sc2.metric("Correct", f"{correct_count}/{answered_count if answered_count else 0}")
    pct = (correct_count / answered_count * 100) if answered_count else 0
    sc3.metric("Current score", f"{pct:.0f}%")

    if st.button("📊 Calculate / refresh my quiz feedback", use_container_width=True):
        if answered_count == 0:
            st.warning("No answers selected yet. Select options deliberately, then calculate again.")
        elif pct <= 40:
            st.warning("You are just starting. Focus on reading code slowly and revisiting the first five modules.")
        elif pct <= 70:
            st.info("Good progress. Practise the Fix-It Lab and Pandas basics again.")
        elif pct <= 90:
            st.success("Strong beginner level. You are ready for small analytics tasks.")
        else:
            st.balloons()
            st.success("Excellent start. Now build small projects and explain your code to someone else.")

        if topic_attempts:
            topic_rows = []
            for topic, marks in sorted(topic_attempts.items()):
                topic_rows.append(
                    {
                        "Topic": topic,
                        "Attempted": len(marks),
                        "Correct": sum(marks),
                        "Accuracy %": round(sum(marks) / len(marks) * 100, 1),
                    }
                )
            st.dataframe(pd.DataFrame(topic_rows), use_container_width=True, hide_index=True)

    st.markdown("### One-screen revision cheatsheet")
    html(
        """
        <div class="cheat">
        <b>Python beginner cheatsheet</b><br><br>
        <code>print("Hello")</code> → show output<br>
        <code>name = "Riya"</code> → store text in a variable<br>
        <code>price = 500</code> → store number in a variable<br>
        <code>sales = [100, 200, 300]</code> → list of values<br>
        <code>sales[0]</code> → first value<br>
        <code>sum(sales)</code> → total<br>
        <code>len(sales)</code> → count<br>
        <code>{"name": "Riya"}</code> → dictionary<br>
        <code>if condition:</code> → decision starts<br>
        <code>for item in items:</code> → repeat work<br>
        <code>def function_name():</code> → reusable recipe<br>
        <code>import pandas as pd</code> → use Pandas<br>
        <code>pd.DataFrame(data)</code> → create table<br><br>
        <b>Golden rule:</b> error messages are clues. Read slowly. Fix one thing at a time.
        </div>
        """
    )

def page_workbook() -> None:
    page_header("Practice Workbook", "A guided set of practice tasks that students can complete after class.")

    tasks = pd.DataFrame(
        {
            "Level": ["Warm-up", "Warm-up", "Basic", "Basic", "Basic", "Analytics", "Analytics", "Project", "Project", "Reflection"],
            "Task": [
                "Print your name and programme.",
                "Create variables for product, price, and quantity.",
                "Calculate revenue from price and quantity.",
                "Create a list of five sales values and calculate total sales.",
                "Create a dictionary for a customer record.",
                "Use if-else to classify high and low sales.",
                "Create a DataFrame with product, sales, and profit.",
                "Find the best-selling product from the DataFrame.",
                "Create a simple bar chart of product sales.",
                "Write three Python errors you now understand.",
            ],
            "Success check": [
                "Output appears correctly.",
                "Variables have clean names.",
                "Revenue is numerical.",
                "sum() and len() are used correctly.",
                "Keys are clear and exact.",
                "Condition uses colon and indentation.",
                "Table displays properly.",
                "idxmax() or sorting is used.",
                "Chart has readable labels.",
                "Explanation is in your own words.",
            ],
        }
    )
    st.dataframe(tasks, use_container_width=True, hide_index=True)

    callout("activity", "Suggested homework", "Pick one dataset from your internship, SIP, classroom assignment, or daily life. Create a tiny table with 5 rows and 3 columns, then calculate one useful metric.")

    with st.expander("✅ Click to reveal a complete practice solution template"):
        code_explain(
            """
            import pandas as pd

            data = {
                "Product": ["A", "B", "C", "D", "E"],
                "Units": [10, 20, 15, 12, 18],
                "Price": [100, 150, 120, 200, 80]
            }

            df = pd.DataFrame(data)
            df["Revenue"] = df["Units"] * df["Price"]

            print(df)
            print("Total revenue:", df["Revenue"].sum())
            print("Best product:", df.loc[df["Revenue"].idxmax(), "Product"])
            """
        )


def page_faculty_notes() -> None:
    page_header("Faculty Notes", "A classroom delivery plan for a 75-minute session, plus extension ideas.")

    st.markdown("### Suggested 75-minute teaching flow")
    flow = pd.DataFrame(
        {
            "Time": ["0–8 min", "8–18 min", "18–30 min", "30–42 min", "42–52 min", "52–62 min", "62–70 min", "70–75 min"],
            "Segment": [
                "Welcome and error-first mindset",
                "First code, print, comments, syntax errors",
                "Variables, data types, strings, numbers",
                "Lists, dictionaries, conditions",
                "Loops and functions",
                "Pandas and small tables",
                "Fix-It Lab / Quiz",
                "Reflection and takeaway",
            ],
            "Faculty action": [
                "Reduce fear. Show one error intentionally.",
                "Ask students to read errors aloud.",
                "Use labelled-box analogy.",
                "Connect to Excel and business rules.",
                "Use repetition and recipe analogies.",
                "Show DataFrame as Excel-like table.",
                "Let students answer before reveal.",
                "Ask each student to name one error they can now fix.",
            ],
        }
    )
    st.dataframe(flow, use_container_width=True, hide_index=True)

    callout("concept", "Teaching principle", "Do not rush. For first-time coders, confidence is more important than covering advanced syntax.")
    callout("activity", "Best classroom method", "Show wrong code first, ask students to predict the error, then click to reveal the correct option.")
    callout("business", "Extension idea", "In the next session, connect this app to a CSV file and teach data cleaning, missing values, groupby, and simple dashboarding.")

    st.download_button(
        "📥 Download faculty/session notes",
        data=session_notes(),
        file_name="learn_python_easy_way_faculty_notes.txt",
        mime="text/plain",
        use_container_width=True,
    )



# -----------------------------------------------------------------------------
# Extended one-stop learning content: 500 coding problems, 500 interviews, creator
# -----------------------------------------------------------------------------

def generate_coding_practice_bank() -> list[dict]:
    """Generate 500 original LeetCode-style coding practice prompts.

    The prompts are intentionally original and classroom-friendly. They teach the
    same families of patterns used in coding interviews without copying any
    proprietary problem statements.
    """
    patterns = [
        {
            "pattern": "Array / List basics",
            "difficulty": "Easy",
            "title": "Find total of selected values",
            "prompt": "Given a list of numbers, return the sum of all values that satisfy a simple condition.",
            "io": "Input: [10, 15, 20], condition: value >= 15 → Output: 35",
            "hints": ["Start with total = 0.", "Loop through each value.", "Add only the values that pass the condition."],
            "answer": "Use a loop and an if condition. Keep adding qualifying values into a running total.",
            "code": "def selected_sum(values, limit):\n    total = 0\n    for value in values:\n        if value >= limit:\n            total += value\n    return total",
        },
        {
            "pattern": "Array / List basics",
            "difficulty": "Easy",
            "title": "Find maximum value",
            "prompt": "Given a list of numbers, return the largest value without using complex libraries.",
            "io": "Input: [12, 45, 20] → Output: 45",
            "hints": ["Assume the first value is currently the best.", "Compare every next value with the current best.", "Update the best whenever a larger value appears."],
            "answer": "Track one variable called best and update it while scanning the list.",
            "code": "def find_max(values):\n    if not values:\n        return None\n    best = values[0]\n    for value in values[1:]:\n        if value > best:\n            best = value\n    return best",
        },
        {
            "pattern": "Array / List basics",
            "difficulty": "Easy",
            "title": "Find second largest value",
            "prompt": "Given a list of numbers, return the second largest distinct value.",
            "io": "Input: [10, 30, 20, 30] → Output: 20",
            "hints": ["Remove duplicates first using set().", "Sort the remaining values.", "The second largest is at position -2."],
            "answer": "Convert to a set, sort the values, and return the second last value if it exists.",
            "code": "def second_largest(values):\n    unique_values = sorted(set(values))\n    if len(unique_values) < 2:\n        return None\n    return unique_values[-2]",
        },
        {
            "pattern": "Hash map / Dictionary",
            "difficulty": "Easy",
            "title": "Count frequencies",
            "prompt": "Given a list of items, count how many times each item appears.",
            "io": "Input: ['A', 'B', 'A'] → Output: {'A': 2, 'B': 1}",
            "hints": ["Create an empty dictionary.", "For every item, increase its count.", "Use dict.get(item, 0) to avoid KeyError."],
            "answer": "Use a dictionary where each key is the item and each value is the count.",
            "code": "def count_frequency(items):\n    counts = {}\n    for item in items:\n        counts[item] = counts.get(item, 0) + 1\n    return counts",
        },
        {
            "pattern": "Hash map / Dictionary",
            "difficulty": "Easy",
            "title": "Find first repeated item",
            "prompt": "Given a list, return the first value that appears more than once while reading left to right.",
            "io": "Input: [5, 2, 7, 2, 5] → Output: 2",
            "hints": ["Use a set to remember what you have already seen.", "Scan from left to right.", "If an item is already in the set, return it."],
            "answer": "A set gives quick membership checking for seen items.",
            "code": "def first_repeat(items):\n    seen = set()\n    for item in items:\n        if item in seen:\n            return item\n        seen.add(item)\n    return None",
        },
        {
            "pattern": "Two pointers",
            "difficulty": "Easy",
            "title": "Check palindrome text",
            "prompt": "Given a word or phrase, check whether it reads the same forward and backward after ignoring spaces and case.",
            "io": "Input: 'Madam' → Output: True",
            "hints": ["Clean the string first using lower().", "Compare left and right characters.", "Move the two pointers inward."],
            "answer": "Use two pointers: one starting at the left and one at the right.",
            "code": "def is_palindrome(text):\n    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())\n    left, right = 0, len(cleaned) - 1\n    while left < right:\n        if cleaned[left] != cleaned[right]:\n            return False\n        left += 1\n        right -= 1\n    return True",
        },
        {
            "pattern": "Two pointers",
            "difficulty": "Medium",
            "title": "Find pair with target sum in sorted list",
            "prompt": "Given a sorted list of numbers and a target, return one pair of values whose sum equals the target.",
            "io": "Input: [1, 2, 4, 7], target 9 → Output: (2, 7)",
            "hints": ["Start one pointer at the beginning and one at the end.", "If sum is too small, move left forward.", "If sum is too large, move right backward."],
            "answer": "Because the list is sorted, two pointers can search efficiently.",
            "code": "def target_pair_sorted(values, target):\n    left, right = 0, len(values) - 1\n    while left < right:\n        total = values[left] + values[right]\n        if total == target:\n            return values[left], values[right]\n        if total < target:\n            left += 1\n        else:\n            right -= 1\n    return None",
        },
        {
            "pattern": "Sliding window",
            "difficulty": "Medium",
            "title": "Maximum sum of fixed-size window",
            "prompt": "Given a list of numbers and a window size k, find the maximum sum of any k consecutive values.",
            "io": "Input: [2, 3, 5, 1], k=2 → Output: 8",
            "hints": ["First calculate the sum of the first k values.", "Slide the window by subtracting the outgoing value and adding the incoming value.", "Track the maximum seen so far."],
            "answer": "A sliding window avoids recalculating every window from scratch.",
            "code": "def max_window_sum(values, k):\n    if k <= 0 or k > len(values):\n        return None\n    window_sum = sum(values[:k])\n    best = window_sum\n    for i in range(k, len(values)):\n        window_sum += values[i] - values[i - k]\n        best = max(best, window_sum)\n    return best",
        },
        {
            "pattern": "Sliding window",
            "difficulty": "Medium",
            "title": "Longest substring without repeated characters",
            "prompt": "Given a string, find the length of the longest continuous substring with no repeated characters.",
            "io": "Input: 'abca' → Output: 3",
            "hints": ["Use a left boundary for the current window.", "Store last seen positions in a dictionary.", "Move left when a repeated character appears inside the current window."],
            "answer": "Track a moving window that always contains unique characters.",
            "code": "def longest_unique_substring(text):\n    last_seen = {}\n    left = 0\n    best = 0\n    for right, ch in enumerate(text):\n        if ch in last_seen and last_seen[ch] >= left:\n            left = last_seen[ch] + 1\n        last_seen[ch] = right\n        best = max(best, right - left + 1)\n    return best",
        },
        {
            "pattern": "Prefix sum",
            "difficulty": "Medium",
            "title": "Range sum queries",
            "prompt": "Given a list of numbers, answer repeated questions asking for the sum between two positions.",
            "io": "Input: [2, 4, 6], query 0..1 → Output: 6",
            "hints": ["Create a prefix list where prefix[i] stores sum before i.", "Sum from left to right is prefix[right+1] - prefix[left].", "Prefix sums are useful for repeated queries."],
            "answer": "Precompute prefix sums once and answer each query quickly.",
            "code": "def build_prefix(values):\n    prefix = [0]\n    for value in values:\n        prefix.append(prefix[-1] + value)\n    return prefix\n\ndef range_sum(prefix, left, right):\n    return prefix[right + 1] - prefix[left]",
        },
        {
            "pattern": "Sorting",
            "difficulty": "Easy",
            "title": "Sort records by score",
            "prompt": "Given a list of records, sort them by a numeric score from highest to lowest.",
            "io": "Input: [{'name':'A','score':80}, {'name':'B','score':90}] → B first",
            "hints": ["Use sorted().", "Pass a key function.", "Use reverse=True for descending order."],
            "answer": "Sort dictionaries using a lambda that extracts the score.",
            "code": "def sort_by_score(records):\n    return sorted(records, key=lambda row: row['score'], reverse=True)",
        },
        {
            "pattern": "Binary search",
            "difficulty": "Medium",
            "title": "Search in sorted values",
            "prompt": "Given a sorted list and a target, return the index of the target or -1 if absent.",
            "io": "Input: [10, 20, 30], target=20 → Output: 1",
            "hints": ["Keep low and high positions.", "Check the middle value.", "Remove half of the search space each time."],
            "answer": "Binary search repeatedly halves the search range.",
            "code": "def binary_search(values, target):\n    low, high = 0, len(values) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if values[mid] == target:\n            return mid\n        if values[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1",
        },
        {
            "pattern": "Stack",
            "difficulty": "Easy",
            "title": "Validate brackets",
            "prompt": "Given a string containing brackets, check whether every opening bracket closes correctly.",
            "io": "Input: '([])' → Output: True",
            "hints": ["Use a stack list.", "Push opening brackets.", "When closing bracket appears, compare with the last opening bracket."],
            "answer": "A stack remembers the most recent unmatched opening bracket.",
            "code": "def valid_brackets(text):\n    pairs = {')': '(', ']': '[', '}': '{'}\n    stack = []\n    for ch in text:\n        if ch in '([{':\n            stack.append(ch)\n        elif ch in pairs:\n            if not stack or stack.pop() != pairs[ch]:\n                return False\n    return len(stack) == 0",
        },
        {
            "pattern": "Stack",
            "difficulty": "Medium",
            "title": "Next greater value",
            "prompt": "For each value in a list, find the next value to its right that is greater.",
            "io": "Input: [2, 1, 3] → Output: [3, 3, -1]",
            "hints": ["Scan from right to left.", "Use a stack of useful future values.", "Remove smaller or equal values from the stack."],
            "answer": "A decreasing stack keeps only values that may become next greater answers.",
            "code": "def next_greater(values):\n    result = [-1] * len(values)\n    stack = []\n    for i in range(len(values) - 1, -1, -1):\n        while stack and stack[-1] <= values[i]:\n            stack.pop()\n        if stack:\n            result[i] = stack[-1]\n        stack.append(values[i])\n    return result",
        },
        {
            "pattern": "Greedy",
            "difficulty": "Easy",
            "title": "Best single buy-sell profit",
            "prompt": "Given daily prices, find the maximum profit from one buy and one later sell.",
            "io": "Input: [7, 1, 5, 3] → Output: 4",
            "hints": ["Track the lowest price seen so far.", "At each day, calculate profit if sold today.", "Keep the best profit."],
            "answer": "Buy at the lowest earlier price and sell when current price gives maximum profit.",
            "code": "def max_profit_once(prices):\n    min_price = float('inf')\n    best_profit = 0\n    for price in prices:\n        min_price = min(min_price, price)\n        best_profit = max(best_profit, price - min_price)\n    return best_profit",
        },
        {
            "pattern": "Greedy",
            "difficulty": "Medium",
            "title": "Minimum intervals to cover tasks",
            "prompt": "Given intervals of availability, merge overlapping intervals into clean time blocks.",
            "io": "Input: [(1,3), (2,5), (7,8)] → Output: [(1,5), (7,8)]",
            "hints": ["Sort intervals by start time.", "Compare each interval with the last merged interval.", "Merge when overlapping; otherwise append."],
            "answer": "Sorting makes it easy to decide whether the current interval overlaps the previous merged block.",
            "code": "def merge_intervals(intervals):\n    if not intervals:\n        return []\n    intervals = sorted(intervals)\n    merged = [intervals[0]]\n    for start, end in intervals[1:]:\n        last_start, last_end = merged[-1]\n        if start <= last_end:\n            merged[-1] = (last_start, max(last_end, end))\n        else:\n            merged.append((start, end))\n    return merged",
        },
        {
            "pattern": "Recursion",
            "difficulty": "Medium",
            "title": "Factorial using recursion",
            "prompt": "Compute factorial of n using a function that calls itself.",
            "io": "Input: 5 → Output: 120",
            "hints": ["Define the base case first.", "factorial(0) and factorial(1) are 1.", "For larger n, multiply n by factorial(n-1)."],
            "answer": "Recursion needs a stopping condition and a smaller version of the same problem.",
            "code": "def factorial(n):\n    if n < 0:\n        raise ValueError('n must be non-negative')\n    if n in (0, 1):\n        return 1\n    return n * factorial(n - 1)",
        },
        {
            "pattern": "Dynamic programming",
            "difficulty": "Medium",
            "title": "Climb steps with one or two moves",
            "prompt": "A person can climb 1 or 2 steps at a time. Count how many ways there are to reach step n.",
            "io": "Input: 4 → Output: 5",
            "hints": ["Ways to reach n = ways to reach n-1 + ways to reach n-2.", "Start with small base cases.", "Use a loop to avoid repeated recursion."],
            "answer": "This is the Fibonacci idea applied to steps.",
            "code": "def climb_ways(n):\n    if n <= 1:\n        return 1\n    prev2, prev1 = 1, 1\n    for _ in range(2, n + 1):\n        current = prev1 + prev2\n        prev2, prev1 = prev1, current\n    return prev1",
        },
        {
            "pattern": "Dynamic programming",
            "difficulty": "Medium",
            "title": "Maximum subarray sum",
            "prompt": "Given a list of numbers, find the maximum possible sum of a continuous block.",
            "io": "Input: [-2, 3, -1, 4] → Output: 6",
            "hints": ["At each value, decide whether to start a new block or extend the old block.", "Track current best ending here.", "Track global best."],
            "answer": "Kadane-style thinking keeps the best subarray ending at the current position.",
            "code": "def max_subarray_sum(values):\n    if not values:\n        return 0\n    current = best = values[0]\n    for value in values[1:]:\n        current = max(value, current + value)\n        best = max(best, current)\n    return best",
        },
        {
            "pattern": "Linked list thinking",
            "difficulty": "Medium",
            "title": "Reverse a linked chain conceptually",
            "prompt": "Given nodes connected one after another, reverse the direction of links.",
            "io": "Input: 1→2→3 → Output: 3→2→1",
            "hints": ["Keep previous, current, and next pointers.", "Store next before changing the link.", "Move previous and current forward."],
            "answer": "Reverse links one node at a time while preserving access to the remaining chain.",
            "code": "def reverse_linked_list(head):\n    previous = None\n    current = head\n    while current:\n        next_node = current.next\n        current.next = previous\n        previous = current\n        current = next_node\n    return previous",
        },
        {
            "pattern": "Tree traversal",
            "difficulty": "Medium",
            "title": "In-order tree traversal",
            "prompt": "Visit a binary tree in left-root-right order and return the values.",
            "io": "Input: tree root → Output: values in in-order sequence",
            "hints": ["First visit the left child.", "Then record the current node.", "Then visit the right child."],
            "answer": "Recursive traversal naturally follows the tree structure.",
            "code": "def inorder(root):\n    if root is None:\n        return []\n    return inorder(root.left) + [root.value] + inorder(root.right)",
        },
        {
            "pattern": "Graph traversal",
            "difficulty": "Medium",
            "title": "Breadth-first search from a start node",
            "prompt": "Given a graph as a dictionary of neighbours, visit nodes level by level from a start node.",
            "io": "Input: {'A':['B','C'], 'B':[]} start A → Output includes A, B, C",
            "hints": ["Use a queue.", "Use a set to avoid visiting the same node twice.", "Add neighbours to the queue."],
            "answer": "BFS uses a queue to explore nearby nodes before distant nodes.",
            "code": "from collections import deque\n\ndef bfs(graph, start):\n    visited = set([start])\n    order = []\n    queue = deque([start])\n    while queue:\n        node = queue.popleft()\n        order.append(node)\n        for neighbour in graph.get(node, []):\n            if neighbour not in visited:\n                visited.add(neighbour)\n                queue.append(neighbour)\n    return order",
        },
        {
            "pattern": "Pandas analytics",
            "difficulty": "Easy",
            "title": "Group sales by category",
            "prompt": "Given a table with Category and Sales columns, calculate total sales by category.",
            "io": "Input: DataFrame with Category, Sales → Output: category-wise sales table",
            "hints": ["Use groupby on Category.", "Select the Sales column.", "Use sum() and reset_index()."],
            "answer": "Pandas groupby summarises rows by a categorical column.",
            "code": "def sales_by_category(df):\n    return df.groupby('Category')['Sales'].sum().reset_index()",
        },
        {
            "pattern": "Pandas analytics",
            "difficulty": "Easy",
            "title": "Create revenue column",
            "prompt": "Given Units and Price columns, create a Revenue column in a table.",
            "io": "Input: Units=10, Price=50 → Revenue=500",
            "hints": ["Use column multiplication.", "Revenue = Units * Price.", "Store the result in a new column."],
            "answer": "DataFrame columns can be multiplied row-wise directly.",
            "code": "def add_revenue(df):\n    df = df.copy()\n    df['Revenue'] = df['Units'] * df['Price']\n    return df",
        },
        {
            "pattern": "Data cleaning",
            "difficulty": "Easy",
            "title": "Remove blank text around names",
            "prompt": "Given a list of names with extra spaces, return clean names.",
            "io": "Input: [' Riya ', 'Aman'] → Output: ['Riya', 'Aman']",
            "hints": ["Use strip() on each name.", "Use a list comprehension.", "Think of this as cleaning messy Excel text."],
            "answer": "strip() removes leading and trailing spaces.",
            "code": "def clean_names(names):\n    return [name.strip() for name in names]",
        },
        {
            "pattern": "Data cleaning",
            "difficulty": "Easy",
            "title": "Replace missing values",
            "prompt": "Given a list with None values, replace missing values with a chosen default.",
            "io": "Input: [10, None, 20], default=0 → Output: [10, 0, 20]",
            "hints": ["Loop through the list.", "Check if value is None.", "Use default when the value is missing."],
            "answer": "Missing values must be handled before calculation.",
            "code": "def fill_missing(values, default=0):\n    return [default if value is None else value for value in values]",
        },
        {
            "pattern": "Business rules",
            "difficulty": "Easy",
            "title": "Classify customers by rating",
            "prompt": "Given a customer rating, return a service label such as Excellent, Good, or Follow-up needed.",
            "io": "Input: 2.5 → Output: Follow-up needed",
            "hints": ["Use if-elif-else.", "Start from the highest rating condition.", "Return a clear business label."],
            "answer": "Conditions translate numeric values into decision labels.",
            "code": "def classify_rating(rating):\n    if rating >= 4.5:\n        return 'Excellent'\n    elif rating >= 3.5:\n        return 'Good'\n    else:\n        return 'Follow-up needed'",
        },
    ]
    contexts = [
        "retail sales", "student marks", "customer ratings", "hospital waiting time", "sports workload",
        "marketing campaign", "inventory stock", "loan applications", "employee attrition", "website traffic",
        "SIP project data", "branch performance", "product margin", "delivery delay", "patient appointments",
        "class attendance", "credit risk flags", "app usage", "survey feedback", "budget planning",
    ]
    bank: list[dict] = []
    qid = 1
    while len(bank) < 500:
        for pattern in patterns:
            if len(bank) >= 500:
                break
            context = contexts[(qid - 1) % len(contexts)]
            difficulty = pattern["difficulty"]
            if qid % 11 == 0:
                difficulty = "Hard" if pattern["difficulty"] == "Medium" else pattern["difficulty"]
            bank.append(
                {
                    "id": qid,
                    "title": f"{pattern['title']} — {context.title()} #{qid:03d}",
                    "difficulty": difficulty,
                    "pattern": pattern["pattern"],
                    "prompt": f"Context: {context}. {pattern['prompt']} Write a Python function and handle simple edge cases.",
                    "input_output": pattern["io"],
                    "hints": pattern["hints"],
                    "answer": pattern["answer"],
                    "code": pattern["code"],
                }
            )
            qid += 1
    return bank


def generate_interview_bank() -> list[dict]:
    categories = {
        "Python basics": [
            ("What is Python and why is it useful for management students?", "Python is a readable programming language used for automation, analytics, dashboards, machine learning, and reproducible decision support. Managers benefit because Python reduces repetitive Excel work and supports data-backed decisions."),
            ("What is a variable in Python?", "A variable is a named container for a value. For example, sales = 500 stores 500 under the name sales."),
            ("Why is Python called case-sensitive?", "Because Python treats Sales, sales, and SALES as different names. This is a common beginner source of NameError."),
            ("What is the difference between a string and an integer?", "A string is text such as '500', while an integer is a whole number such as 500. Mathematical calculations require numeric types."),
            ("What does print() do?", "print() displays output on the screen. It is useful for checking values while learning and debugging."),
            ("What is a comment?", "A comment is a note for humans that Python ignores. It starts with # and explains code intent."),
            ("What is type conversion?", "Type conversion changes one type into another, such as int('25') to convert text into a number."),
            ("What is the use of len()?", "len() returns the number of items in a collection or characters in a string."),
            ("What does input() do?", "input() takes text from the user. The result is always a string unless converted."),
            ("Why should variable names be meaningful?", "Meaningful names make code easier to read, maintain, and explain to others."),
        ],
        "Errors and debugging": [
            ("What is a SyntaxError?", "A SyntaxError means Python grammar is broken, often due to missing quotes, brackets, commas, or colons."),
            ("What is a NameError?", "A NameError happens when Python sees a name that has not been defined or is spelled differently."),
            ("What is a TypeError?", "A TypeError happens when an operation is applied to incompatible data types, such as adding text and number."),
            ("How should a beginner read an error message?", "Read the error name, line number, and the line of code mentioned. Fix one issue at a time and run again."),
            ("What is an IndexError?", "An IndexError happens when you ask for a list position that does not exist."),
            ("What is a KeyError?", "A KeyError happens when a dictionary key or DataFrame column name is missing or misspelled."),
            ("What is an IndentationError?", "It means Python expected proper spacing. In Python, indentation shows which lines belong together."),
            ("Why should we not panic after seeing an error?", "Errors are clues. They tell us what Python could not understand or execute."),
            ("What is debugging?", "Debugging is the process of finding, understanding, and fixing problems in code."),
            ("What is a simple debugging habit?", "Print intermediate values and check assumptions step by step."),
        ],
        "Data structures": [
            ("What is a list?", "A list stores multiple values in order, such as sales = [100, 200, 300]."),
            ("What is a dictionary?", "A dictionary stores key-value pairs, such as {'name': 'Riya', 'marks': 90}."),
            ("How is a tuple different from a list?", "A tuple is ordered like a list but cannot be changed after creation."),
            ("What is a set?", "A set stores unique values and is useful for removing duplicates or membership checking."),
            ("Why does Python start list indexing at 0?", "The first position is index 0. This is a programming convention and must be remembered while accessing lists."),
            ("How do you add an item to a list?", "Use append(), for example sales.append(500)."),
            ("How do you access a dictionary value?", "Use the key, for example student['marks']."),
            ("When should you use a dictionary?", "Use it when each value needs a label, such as a customer profile or product record."),
            ("What does sorted() do?", "sorted() returns a sorted version of a collection."),
            ("What is a nested data structure?", "It is a structure inside another, such as a list of dictionaries representing rows."),
        ],
        "Control flow": [
            ("What is an if statement?", "An if statement lets Python take action when a condition is true."),
            ("What is elif?", "elif means else-if. It checks another condition if the previous condition was false."),
            ("What is else?", "else gives the default action when earlier conditions are false."),
            ("What is a for loop?", "A for loop repeats work for every item in a collection."),
            ("What is a while loop?", "A while loop repeats as long as a condition remains true."),
            ("What is break?", "break stops a loop early."),
            ("What is continue?", "continue skips the current loop step and moves to the next one."),
            ("Why is indentation important in conditions and loops?", "Indentation shows which statements belong inside the condition or loop."),
            ("What is a boolean expression?", "It is an expression that evaluates to True or False."),
            ("Give a business example of if-else.", "If rating < 3, flag customer for follow-up; else mark as satisfactory."),
        ],
        "Functions and OOP": [
            ("What is a function?", "A function is a reusable block of code that performs a specific task."),
            ("Why use functions?", "Functions reduce repetition, improve clarity, and make code easier to test."),
            ("What is a parameter?", "A parameter is an input variable listed in a function definition."),
            ("What is a return value?", "A return value is the output that a function sends back."),
            ("What is scope?", "Scope defines where a variable can be accessed."),
            ("What is a lambda function?", "A lambda is a short anonymous function, often used for quick transformations."),
            ("What is a class?", "A class is a blueprint for creating objects with data and behaviour."),
            ("What is an object?", "An object is an instance of a class."),
            ("What is inheritance?", "Inheritance lets one class reuse properties and methods from another class."),
            ("What is encapsulation?", "Encapsulation groups data and methods together and controls access to internal details."),
        ],
        "Pandas and analytics": [
            ("What is Pandas?", "Pandas is a Python library for working with tables, similar to Excel inside Python."),
            ("What is a DataFrame?", "A DataFrame is a table with rows and columns."),
            ("What does df.head() do?", "It shows the first few rows of a DataFrame."),
            ("How do you select a column in Pandas?", "Use df['ColumnName']."),
            ("What does groupby() do?", "groupby() groups rows by a category and applies summary calculations."),
            ("How do you filter rows?", "Use a condition such as df[df['Sales'] > 1000]."),
            ("What does isnull() show?", "It identifies missing values."),
            ("What does fillna() do?", "fillna() replaces missing values with a chosen value."),
            ("What is merge() used for?", "merge() combines tables using common columns, similar to lookup/join operations."),
            ("Why is Pandas important for managers?", "It helps clean, summarize, and analyse business data reproducibly."),
        ],
        "Visualization": [
            ("When should you use a bar chart?", "Use a bar chart to compare categories such as product sales or department counts."),
            ("When should you use a line chart?", "Use a line chart to show trends over time."),
            ("When should you use a scatter plot?", "Use it to examine relationships between two numeric variables."),
            ("When should you use a histogram?", "Use it to understand the distribution of a numeric variable."),
            ("What makes a chart effective?", "A clear title, readable labels, correct chart type, and one main message."),
            ("Why avoid too many pie slices?", "Many slices make comparisons difficult. A bar chart is clearer for many categories."),
            ("What is a heatmap?", "A heatmap uses color intensity to show values in a matrix or table."),
            ("What is a Pareto chart?", "It combines ranked bars with cumulative percentage to identify the few causes behind most impact."),
            ("What is chart junk?", "Unnecessary visual decoration that distracts from the message."),
            ("What is a managerial insight from a chart?", "It is a clear interpretation that supports a decision or action."),
        ],
        "SQL and databases": [
            ("What is SQL?", "SQL is a language used to query and manage relational databases."),
            ("What does SELECT do?", "SELECT retrieves columns from a database table."),
            ("What does WHERE do?", "WHERE filters rows based on a condition."),
            ("What does GROUP BY do?", "GROUP BY summarizes rows by categories."),
            ("What is a primary key?", "A primary key uniquely identifies each row in a table."),
            ("What is a foreign key?", "A foreign key links one table to another."),
            ("What is a join?", "A join combines rows from multiple tables using related columns."),
            ("What is the difference between INNER JOIN and LEFT JOIN?", "INNER JOIN keeps only matches; LEFT JOIN keeps all left-table rows and matching right-table data."),
            ("Why do analysts use databases instead of only Excel?", "Databases handle larger, shared, structured, and more reliable data."),
            ("How does SQL connect with Python?", "Python can query databases, load results into Pandas, and automate analytics workflows."),
        ],
        "Statistics and ML": [
            ("What is mean?", "Mean is the average value: total divided by count."),
            ("What is median?", "Median is the middle value after sorting."),
            ("What is standard deviation?", "It measures how spread out values are from the average."),
            ("What is correlation?", "Correlation measures the strength and direction of association between two numeric variables."),
            ("What is supervised learning?", "A model learns from input data with known target labels or outcomes."),
            ("What is classification?", "Classification predicts categories, such as churn yes/no."),
            ("What is regression?", "Regression predicts numeric values, such as sales or price."),
            ("What is overfitting?", "Overfitting happens when a model memorizes training data but performs poorly on new data."),
            ("What is train-test split?", "It divides data into training data for learning and test data for evaluation."),
            ("What is model accuracy?", "Accuracy is the share of correct predictions out of total predictions for classification."),
        ],
        "Business analytics": [
            ("How do you calculate revenue?", "Revenue = units sold × selling price."),
            ("How do you calculate profit?", "Profit = revenue − cost."),
            ("What is profit margin?", "Profit margin = profit / revenue × 100."),
            ("What is ROI?", "ROI compares return against investment, often as (gain − cost) / cost × 100."),
            ("What is customer segmentation?", "It groups customers with similar characteristics or behaviours."),
            ("What is churn?", "Churn means customers leaving or becoming inactive."),
            ("What is inventory reorder point?", "It is the stock level at which new inventory should be ordered."),
            ("What is a KPI?", "A KPI is a key performance indicator used to track progress toward a goal."),
            ("What is a dashboard?", "A dashboard displays important metrics and visuals for quick decision-making."),
            ("Why should analytics end with action?", "Because numbers are valuable only when they improve decisions, planning, or outcomes."),
        ],
    }
    bank: list[dict] = []
    idx = 1
    levels = ["Beginner", "Intermediate", "Applied", "Managerial", "Interview-ready"]
    for category, qa_pairs in categories.items():
        for repeat in range(5):
            for question, answer in qa_pairs:
                if len(bank) >= 500:
                    break
                level = levels[repeat % len(levels)]
                bank.append(
                    {
                        "id": idx,
                        "category": category,
                        "level": level,
                        "question": f"{question} ({level} angle #{repeat + 1})",
                        "answer": answer,
                        "talking_points": "Use a simple definition, give a tiny example, mention one common mistake, and connect it to a business decision or analytics task.",
                    }
                )
                idx += 1
            if len(bank) >= 500:
                break
        if len(bank) >= 500:
            break
    return bank


CODING_BANK = generate_coding_practice_bank()
INTERVIEW_BANK = generate_interview_bank()


def filter_records(records: list[dict], search: str, field_names: list[str]) -> list[dict]:
    if not search:
        return records
    query = search.lower().strip()
    result = []
    for row in records:
        combined = " ".join(str(row.get(field, "")) for field in field_names).lower()
        if query in combined:
            result.append(row)
    return result


def page_coding_practice_500() -> None:
    page_header("Coding Practice 500", "Original LeetCode-style Python practice problems with hints, pattern labels, and click-to-reveal solutions.")

    callout(
        "concept",
        "Important note",
        "This section provides 500 original coding-practice prompts inspired by common interview patterns. It does not copy proprietary LeetCode problem statements. Students can use these to build the same problem-solving muscles safely.",
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Practice problems", len(CODING_BANK))
    col2.metric("Patterns", len({q["pattern"] for q in CODING_BANK}))
    col3.metric("Difficulty levels", len({q["difficulty"] for q in CODING_BANK}))
    col4.metric("Answer mode", "Reveal button")

    st.markdown("### How to use this page")
    flow_diagram([
        ("Pick pattern", "Arrays, hash maps, DP, graphs"),
        ("Read prompt", "Understand input and output"),
        ("Use hints", "One hint at a time"),
        ("Try code", "Write before revealing"),
        ("Reveal", "Compare with solution"),
    ])

    patterns = sorted({q["pattern"] for q in CODING_BANK})
    difficulties = sorted({q["difficulty"] for q in CODING_BANK})

    with st.container(border=True):
        c1, c2, c3 = st.columns([1.3, 1.1, 1.6])
        selected_pattern = c1.selectbox("Pattern", ["All"] + patterns)
        selected_difficulty = c2.selectbox("Difficulty", ["All"] + difficulties)
        search = c3.text_input("Search problems", placeholder="Try: pandas, graph, window, rating, revenue")

    filtered = CODING_BANK
    if selected_pattern != "All":
        filtered = [q for q in filtered if q["pattern"] == selected_pattern]
    if selected_difficulty != "All":
        filtered = [q for q in filtered if q["difficulty"] == selected_difficulty]
    filtered = filter_records(filtered, search, ["title", "pattern", "difficulty", "prompt"])

    st.markdown(f"### Showing {len(filtered)} matching problems")
    table = pd.DataFrame(filtered)[["id", "title", "difficulty", "pattern"]]
    st.dataframe(table, use_container_width=True, hide_index=True)

    csv = pd.DataFrame(CODING_BANK).drop(columns=["hints"]).to_csv(index=False)
    st.download_button("📥 Download full 500-problem coding bank as CSV", csv, "coding_practice_500.csv", "text/csv", use_container_width=True)

    if not filtered:
        st.warning("No problem matched your filter. Clear search or choose All.")
        return

    selected_id = st.selectbox(
        "Open one problem for detailed practice",
        [q["id"] for q in filtered],
        format_func=lambda x: f"#{x:03d} — {next(q['title'] for q in CODING_BANK if q['id'] == x)}",
    )
    problem = next(q for q in CODING_BANK if q["id"] == selected_id)

    with st.container(border=True):
        st.caption(f"Pattern: {problem['pattern']} | Difficulty: {problem['difficulty']} | Problem #{problem['id']:03d}")
        st.markdown(f"### {problem['title']}")
        callout("business", "Problem statement", problem["prompt"])
        callout("note", "Example input/output", problem["input_output"])

        st.markdown("#### Hints")
        for h_idx, hint in enumerate(problem["hints"], start=1):
            if st.button(f"💡 Reveal hint {h_idx}", key=f"coding_hint_{problem['id']}_{h_idx}"):
                st.session_state[f"coding_hint_state_{problem['id']}_{h_idx}"] = True
            if st.session_state.get(f"coding_hint_state_{problem['id']}_{h_idx}", False):
                st.info(hint)

        user_plan = st.text_area("Before revealing the answer, write your planned logic in plain English", key=f"coding_plan_{problem['id']}")
        if user_plan:
            callout("activity", "Good habit", "You wrote the logic first. This is exactly how interview-style coding should be practiced.")

        if st.button("✅ Reveal answer and Python solution", key=f"coding_answer_{problem['id']}", use_container_width=True):
            st.session_state[f"coding_answer_state_{problem['id']}"] = True

        if st.session_state.get(f"coding_answer_state_{problem['id']}", False):
            callout("fix", "Solution idea", problem["answer"])
            st.code(problem["code"], language="python")
            callout("concept", "How to revise", "After reading the solution, close the app and rewrite the function from memory. Then test it with one normal case and one edge case.")


def page_interview_questions_500() -> None:
    page_header("Interview Questions 500", "A structured interview-preparation bank for Python, analytics, Pandas, visualization, SQL, statistics, ML, and business cases.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Interview Q&A", len(INTERVIEW_BANK))
    col2.metric("Categories", len({q["category"] for q in INTERVIEW_BANK}))
    col3.metric("Levels", len({q["level"] for q in INTERVIEW_BANK}))

    callout(
        "concept",
        "How students should prepare",
        "Do not memorise answers word-for-word. Learn the structure: simple definition, tiny example, common mistake, and business connection.",
    )

    categories = sorted({q["category"] for q in INTERVIEW_BANK})
    levels = sorted({q["level"] for q in INTERVIEW_BANK})
    with st.container(border=True):
        c1, c2, c3 = st.columns([1.2, 1.1, 1.7])
        selected_category = c1.selectbox("Category", ["All"] + categories)
        selected_level = c2.selectbox("Level", ["All"] + levels)
        search = c3.text_input("Search interview questions", placeholder="Try: Pandas, error, ROI, groupby, overfitting")

    filtered = INTERVIEW_BANK
    if selected_category != "All":
        filtered = [q for q in filtered if q["category"] == selected_category]
    if selected_level != "All":
        filtered = [q for q in filtered if q["level"] == selected_level]
    filtered = filter_records(filtered, search, ["question", "answer", "category", "level"])

    st.markdown(f"### Showing {len(filtered)} matching interview questions")
    st.dataframe(pd.DataFrame(filtered)[["id", "category", "level", "question"]], use_container_width=True, hide_index=True)

    csv = pd.DataFrame(INTERVIEW_BANK).to_csv(index=False)
    st.download_button("📥 Download full 500 interview Q&A bank as CSV", csv, "interview_questions_500.csv", "text/csv", use_container_width=True)

    if not filtered:
        st.warning("No interview question matched your filter. Clear search or choose All.")
        return

    selected_id = st.selectbox(
        "Open one interview question",
        [q["id"] for q in filtered],
        format_func=lambda x: f"#{x:03d} — {next(q['question'] for q in INTERVIEW_BANK if q['id'] == x)[:95]}",
    )
    qa = next(q for q in INTERVIEW_BANK if q["id"] == selected_id)

    with st.container(border=True):
        st.caption(f"Category: {qa['category']} | Level: {qa['level']} | Question #{qa['id']:03d}")
        st.markdown(f"### {qa['question']}")
        st.text_area("Try answering in your own words first", key=f"interview_try_{qa['id']}", placeholder="Write a 3–5 line answer before revealing.")
        if st.button("✅ Reveal model answer", key=f"interview_reveal_{qa['id']}", use_container_width=True):
            st.session_state[f"interview_reveal_state_{qa['id']}"] = True
        if st.session_state.get(f"interview_reveal_state_{qa['id']}", False):
            callout("fix", "Model answer", qa["answer"])
            callout("business", "How to speak this in interview", qa["talking_points"])

    st.markdown("### Interview answer formula")
    flow_diagram([
        ("Define", "One-line meaning"),
        ("Example", "Tiny Python/business example"),
        ("Mistake", "Common beginner error"),
        ("Decision", "Why it matters"),
    ])


def page_learning_roadmap() -> None:
    page_header("Learning Roadmap", "A practical path to use this app as a one-stop Python learning companion for PGDM-BDA students.")

    roadmap = []
    modules = [
        ("Python comfort", "print, variables, strings, numbers, booleans"),
        ("Data structures", "lists, dictionaries, sets, tuples"),
        ("Logic", "conditions, loops, functions"),
        ("Errors", "read, diagnose, fix, document"),
        ("Pandas", "DataFrame, filter, groupby, missing values"),
        ("Charts", "bar, line, scatter, histogram, heatmap"),
        ("Business cases", "revenue, profit, HR, healthcare, sports, operations"),
        ("Interview practice", "coding patterns and spoken answers"),
    ]
    for day in range(1, 31):
        module = modules[(day - 1) % len(modules)]
        roadmap.append({
            "Day": day,
            "Focus": module[0],
            "Practice": module[1],
            "Output": "Write code, make one mistake deliberately, fix it, and record the lesson.",
        })
    st.dataframe(pd.DataFrame(roadmap), use_container_width=True, hide_index=True)

    st.markdown("### Extra additions included for one-stop learning")
    grid_cards([
        ("500 coding problems", "Pattern-wise practice with hints and revealable solutions."),
        ("500 interview Q&A", "Python, analytics, Pandas, SQL, visualization, ML, and business answers."),
        ("Creator portfolio", "Students can see the academic and applied-AI background behind the app."),
        ("Download banks", "Coding and interview banks can be exported as CSV for offline practice."),
        ("Capstone habit", "Every topic ends with an action: calculate, visualize, interpret, decide."),
        ("No fear learning", "Wrong code first, answer later, confidence always."),
    ])

    st.markdown("### Suggested capstone ideas")
    caps = pd.DataFrame({
        "Capstone": [
            "Retail profit dashboard", "Healthcare waiting-time analysis", "Sports workload tracker", "Marketing ROI comparison",
            "HR attrition risk summary", "Student attendance and marks dashboard", "Inventory reorder assistant",
            "Customer rating follow-up system", "Finance expense tracker", "Research survey analysis",
        ],
        "Core Python skill": [
            "Pandas + charts", "groupby + mean", "lists + line chart", "ROI formula + bar chart",
            "conditions + filters", "DataFrame + if-else", "business rules", "classification rule", "aggregation", "cleaning + visualization",
        ],
        "Managerial question": [
            "Which product deserves attention?", "Where is service delay highest?", "Which player is overloaded?", "Which campaign gives better return?",
            "Which group needs retention action?", "Who may need academic support?", "What should be reordered?", "Which customers need follow-up?", "Where is spending high?", "What does the survey suggest?",
        ]
    })
    st.dataframe(caps, use_container_width=True, hide_index=True)


def page_about_creator() -> None:
    page_header("About the Creator", "Portfolio, teaching philosophy, research areas, and contact details of Dr Alok Tiwari.")

    html(
        """
        <div class="hero">
            <h1>Dr Alok Tiwari</h1>
            <p><b>Assistant Professor · Big Data Analytics · Goa Institute of Management</b><br>
            Building responsible AI for healthcare, education, and decision science.</p>
            <div class="pill-row">
                <span class="pill">Healthcare AI</span>
                <span class="pill">Medical Imaging</span>
                <span class="pill">Explainable AI</span>
                <span class="pill">Python</span>
                <span class="pill">MLOps</span>
                <span class="pill">Management Analytics</span>
            </div>
        </div>
        """
    )

    col1, col2 = st.columns([1.2, 1])
    with col1:
        callout(
            "concept",
            "Profile summary",
            "Dr Alok Tiwari serves as Assistant Professor in Big Data Analytics at Goa Institute of Management. His work connects machine learning, medical imaging, explainable AI, healthcare analytics, and management-focused data science.",
        )
        callout(
            "business",
            "Teaching philosophy",
            "Every technical concept taught to a manager must arrive with a decision they can make, or it is not yet finished.",
        )
        st.link_button("🌐 Open full portfolio website", "https://dr-alok-tiwari.github.io/", use_container_width=True)
    with col2:
        st.markdown("### Core areas")
        st.markdown(
            """
            - Medical Image Analysis  
            - Explainable and Ethical AI  
            - Applied Data Science  
            - Pedagogy and Learning Innovation  
            - Industry-Oriented Analytics  
            - Production-Ready AI Workflows  
            """
        )
        st.markdown("### Tools")
        st.markdown("Python · R · SQL · Pandas · NumPy · Matplotlib · Power BI · TensorFlow · PyTorch · Docker · MLflow · Spark")

    st.markdown("### Academic and professional trajectory")
    timeline = pd.DataFrame({
        "Period": ["2024–Present", "2023", "2022–2023", "2015–2021"],
        "Role": ["Assistant Professor, Big Data Analytics", "Assistant Professor", "Faculty · Data Engineering & AI", "PhD Research · Biomedical Engineering"],
        "Institution": ["Goa Institute of Management", "ATLAS SkillTech University", "uGDX / INSOFE", "IIT (BHU), Varanasi"],
        "Focus": ["Healthcare analytics, AI, MLOps, sports analytics, emerging technology", "Statistics, calculus, industrial analytics", "Python, SQL, ML, CV, cloud, DevOps, big data", "Transfer learning, COVID-19 X-ray, cardiac MRI segmentation"],
    })
    st.dataframe(timeline, use_container_width=True, hide_index=True)

    st.markdown("### Selected project themes")
    grid_cards([
        ("Cardiac MRI segmentation", "Weakly supervised cascaded deep-learning pipeline for clinical imaging."),
        ("COVID-19 X-ray classifier", "Transfer-learning framework for respiratory disease detection."),
        ("Brain stroke detection", "CNN-based neuroimaging work presented internationally."),
        ("Arrhythmia detection", "Signal-processing pipeline using modified Pan-Tompkins logic."),
        ("GenAI teaching frameworks", "Faculty-development curricula for AI-integrated pedagogy."),
        ("Industry analytics pipelines", "Hands-on Python, SQL, Spark, Docker, and cloud workflows."),
    ])

    st.markdown("### Contact")
    st.info("Email: shodhkarta.alok@gmail.com | Portfolio: https://dr-alok-tiwari.github.io/")



# -----------------------------------------------------------------------------
# Enhanced answer explanations and VS-Code-style IDE workspace
# -----------------------------------------------------------------------------

def extract_first_function_name(code: str) -> str | None:
    import ast
    try:
        tree = ast.parse(code)
        for node in tree.body:
            if isinstance(node, ast.FunctionDef):
                return node.name
    except Exception:
        return None
    return None


def extract_function_signature(code: str) -> tuple[str, list[str]]:
    import ast
    try:
        tree = ast.parse(code)
        for node in tree.body:
            if isinstance(node, ast.FunctionDef):
                args = [arg.arg for arg in node.args.args]
                return node.name, args
    except Exception:
        pass
    return "solve", ["data"]


def starter_code_for_problem(problem: dict) -> str:
    function_name, args = extract_function_signature(problem.get("code", ""))
    arg_text = ", ".join(args)
    tests = default_test_calls(function_name)
    if tests:
        test_block = "\n\n# Try sample tests\n" + "\n".join(tests)
    else:
        test_block = f"\n\n# Try sample tests\nprint({function_name}({', '.join('...' for _ in args)}))"
    return f"def {function_name}({arg_text}):\n    # Write your logic here\n    pass{test_block}\n"


def default_test_calls(function_name: str) -> list[str]:
    tests = {
        "selected_sum": ["print(selected_sum([10, 15, 20], 15))  # expected: 35", "print(selected_sum([1, 2, 3], 10))  # expected: 0"],
        "find_max": ["print(find_max([12, 45, 20]))  # expected: 45", "print(find_max([]))  # expected: None"],
        "second_largest": ["print(second_largest([10, 30, 20, 30]))  # expected: 20", "print(second_largest([5]))  # expected: None"],
        "count_frequency": ["print(count_frequency(['A', 'B', 'A']))  # expected: {'A': 2, 'B': 1}"],
        "first_repeat": ["print(first_repeat([5, 2, 7, 2, 5]))  # expected: 2", "print(first_repeat([1, 2, 3]))  # expected: None"],
        "is_palindrome": ["print(is_palindrome('Madam'))  # expected: True", "print(is_palindrome('Python'))  # expected: False"],
        "target_pair_sorted": ["print(target_pair_sorted([1, 2, 4, 7], 9))  # expected: (2, 7)", "print(target_pair_sorted([1, 3, 5], 20))  # expected: None"],
        "max_window_sum": ["print(max_window_sum([2, 3, 5, 1], 2))  # expected: 8", "print(max_window_sum([1, 2], 3))  # expected: None"],
        "longest_unique_substring": ["print(longest_unique_substring('abca'))  # expected: 3", "print(longest_unique_substring('bbbbb'))  # expected: 1"],
        "build_prefix": ["prefix = build_prefix([2, 4, 6])", "print(prefix)  # expected: [0, 2, 6, 12]", "print(range_sum(prefix, 0, 1))  # expected: 6"],
        "range_sum": ["prefix = build_prefix([2, 4, 6])", "print(range_sum(prefix, 1, 2))  # expected: 10"],
        "sort_by_score": ["print(sort_by_score([{'name':'A','score':80}, {'name':'B','score':90}]))  # B first"],
        "binary_search": ["print(binary_search([10, 20, 30], 20))  # expected: 1", "print(binary_search([10, 20, 30], 25))  # expected: -1"],
        "valid_brackets": ["print(valid_brackets('([])'))  # expected: True", "print(valid_brackets('([)]'))  # expected: False"],
        "max_profit_once": ["print(max_profit_once([7, 1, 5, 3, 6, 4]))  # expected: 5", "print(max_profit_once([7, 6, 5]))  # expected: 0"],
        "max_subarray_sum": ["print(max_subarray_sum([-2, 1, -3, 4, -1, 2]))  # expected: 5"],
        "merge_intervals": ["print(merge_intervals([[1, 3], [2, 6], [8, 10]]))  # expected: [[1, 6], [8, 10]]"],
        "next_greater": ["print(next_greater([2, 1, 3]))  # expected: [3, 3, -1]"],
        "factorial": ["print(factorial(5))  # expected: 120", "print(factorial(0))  # expected: 1"],
        "climb_ways": ["print(climb_ways(4))  # expected: 5"],
        "clean_names": ["print(clean_names([' riya ', 'AMAN']))  # expected: ['Riya', 'Aman']"],
        "add_revenue": ["rows = [{'units': 2, 'price': 10}, {'units': 3, 'price': 20}]", "print(add_revenue(rows))  # each row gets revenue"],
        "sales_by_category": ["rows = [{'category':'A','sales':10}, {'category':'A','sales':5}, {'category':'B','sales':7}]", "print(sales_by_category(rows))  # expected: {'A': 15, 'B': 7}"],
        "fill_missing": ["print(fill_missing([10, None, 30], 0))  # expected: [10, 0, 30]"],
        "classify_rating": ["print(classify_rating(4.5))", "print(classify_rating(2.0))"],
        "inorder": ["# Tree example needs a node structure; first understand the recursion pattern.", "print('Create a small tree object, then call inorder(root)')"],
        "reverse_linked_list": ["# Linked-list example needs node objects; first understand pointer reassignment.", "print('Create linked nodes, then call reverse_linked_list(head)')"],
    }
    return tests.get(function_name, [])


def run_python_code_safely(code: str, timeout: int = 5) -> dict:
    """Run learner code in a short-lived subprocess and return terminal-style output.

    This is a classroom convenience runner, not a security sandbox. It keeps the
    Streamlit app responsive by timing out long-running code.
    """
    import os
    import subprocess
    import sys
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as tmp:
        tmp.write(code)
        tmp_path = tmp.name
    try:
        completed = subprocess.run(
            [sys.executable, tmp_path],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return {
            "ok": completed.returncode == 0,
            "stdout": completed.stdout.strip(),
            "stderr": completed.stderr.strip(),
            "returncode": completed.returncode,
        }
    except subprocess.TimeoutExpired:
        return {
            "ok": False,
            "stdout": "",
            "stderr": f"TimeoutError: Code took longer than {timeout} seconds. Check for an infinite loop or very slow logic.",
            "returncode": -1,
        }
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


def interpret_error_message(stderr: str) -> dict:
    text = stderr or ""
    lower = text.lower()
    guides = [
        ("SyntaxError", "Python grammar is broken.", "Check quotes, brackets, commas, equal signs, and colons. Read the line number in the traceback first."),
        ("IndentationError", "A line is not spaced correctly.", "Indent the body of if/for/while/def by the same number of spaces, usually four."),
        ("TabError", "Tabs and spaces are mixed.", "Use spaces consistently. In VS Code, choose 'Convert indentation to spaces'."),
        ("NameError", "Python does not know a variable or function name.", "Check spelling and make sure the variable is created before it is used."),
        ("TypeError", "The operation is using the wrong type of value.", "Print type(value) and check whether you are mixing text, numbers, lists, or dictionaries incorrectly."),
        ("ValueError", "The type may be right, but the actual value is unsuitable.", "Check conversions such as int('abc'), unpacking, or invalid values passed to a function."),
        ("IndexError", "A list position does not exist.", "Remember Python starts at 0. Check len(list_name) before using an index."),
        ("KeyError", "A dictionary key or DataFrame column name was not found.", "Print dictionary.keys() or df.columns and check exact spelling, spaces, and capitalization."),
        ("AttributeError", "The object does not have the method or property you called.", "Check the object type and verify the method name. Example: lists use append(), strings use lower()."),
        ("ModuleNotFoundError", "Python cannot find the imported package.", "Install the package or remove the import. For this app, prefer built-in Python, pandas, and matplotlib."),
        ("ZeroDivisionError", "A number was divided by zero.", "Before division, check whether the denominator is 0 and handle it separately."),
        ("RecursionError", "Recursive calls did not stop.", "Add or fix the base case so the function eventually stops calling itself."),
        ("AssertionError", "A test condition failed.", "Compare your actual output with expected output and inspect the failing edge case."),
    ]
    for name, meaning, action in guides:
        if name.lower() in lower:
            return {"error": name, "meaning": meaning, "action": action}
    if not text:
        return {"error": "No error", "meaning": "The code ran without a Python traceback.", "action": "Check whether the printed output matches the expected answer."}
    last_line = text.strip().splitlines()[-1]
    error_name = last_line.split(":", 1)[0] if ":" in last_line else "Python error"
    return {"error": error_name, "meaning": "Python reported an issue that needs inspection.", "action": "Start from the last line of the traceback, then check the referenced line number."}


def show_terminal_result(result: dict) -> None:
    if result["ok"]:
        callout("fix", "Code ran successfully", "Now compare the terminal output with the expected answer. Passing one example is good, but always test at least one edge case.")
        if result["stdout"]:
            st.code(result["stdout"], language="text")
        else:
            st.info("The code ran, but nothing was printed. Add print(...) or return a value and test the function.")
    else:
        guide = interpret_error_message(result.get("stderr", ""))
        callout("error", f"{guide['error']} detected", f"<b>Meaning:</b> {guide['meaning']}<br><b>Next action:</b> {guide['action']}")
        st.code(result.get("stderr", ""), language="text")


def explain_code_line(line: str) -> str:
    stripped = line.strip()
    if not stripped:
        return "Blank line used only for readability."
    if stripped.startswith("def "):
        return "Defines a reusable function. Inputs are written inside the parentheses."
    if stripped.startswith("if "):
        return "Checks a condition. The indented lines below run only when the condition is True."
    if stripped.startswith("elif "):
        return "Checks another condition only if earlier conditions were False."
    if stripped.startswith("else"):
        return "Runs when the earlier condition was not satisfied."
    if stripped.startswith("for "):
        return "Repeats the indented block for every item in a collection."
    if stripped.startswith("while "):
        return "Repeats while a condition remains True. Always ensure the loop can stop."
    if stripped.startswith("return"):
        return "Sends the final answer back from the function."
    if ".append" in stripped:
        return "Adds a new item to a list."
    if ".get(" in stripped:
        return "Safely reads a dictionary value and uses a default when the key is missing."
    if "sorted(" in stripped:
        return "Creates a sorted version of the values."
    if "set(" in stripped:
        return "Removes duplicates or enables fast membership checking."
    if "+=" in stripped:
        return "Updates a running value by adding something to it."
    if "-=" in stripped:
        return "Updates a running value by subtracting something from it."
    if "=" in stripped:
        return "Creates or updates a variable so Python can remember a value."
    return "Performs one step in the algorithm. Read the variables from left to right."


def render_line_by_line_explanation(code: str) -> None:
    rows = []
    for idx, line in enumerate(code.splitlines(), start=1):
        if line.strip():
            rows.append({"Line": idx, "Code": line, "Beginner explanation": explain_code_line(line)})
    if rows:
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)


def complexity_note(problem: dict) -> str:
    pattern = problem.get("pattern", "").lower()
    if "binary" in pattern:
        return "Time complexity is usually O(log n) because the search space is halved repeatedly. Space complexity is O(1)."
    if "sorting" in pattern or "interval" in problem.get("title", "").lower():
        return "Time complexity is usually O(n log n) because sorting is involved. Space depends on the output structure."
    if "sliding" in pattern or "two pointers" in pattern or "hash" in pattern or "array" in pattern or "stack" in pattern or "prefix" in pattern:
        return "Time complexity is usually O(n) because each item is processed a limited number of times. Space may be O(1) or O(n), depending on extra structures used."
    if "dynamic" in pattern:
        return "Time complexity is usually O(n) when each subproblem is solved once. Space can often be optimized."
    if "tree" in pattern or "linked" in pattern:
        return "Time complexity is usually O(n) because each node is visited once. Space depends on recursion or auxiliary structures."
    return "Estimate complexity by counting how many times the input is scanned and whether extra lists, dictionaries, or sets are created."


def common_mistakes_note(problem: dict) -> str:
    pattern = problem.get("pattern", "").lower()
    if "array" in pattern:
        return "Common mistakes: forgetting empty-list handling, using the wrong index, and assuming Python starts counting from 1."
    if "hash" in pattern:
        return "Common mistakes: causing KeyError by using a missing key, forgetting to update counts, and confusing keys with values."
    if "two pointers" in pattern:
        return "Common mistakes: not moving a pointer, moving the wrong pointer, or stopping one step too early."
    if "sliding" in pattern:
        return "Common mistakes: recalculating every window, not removing the outgoing item, and mishandling k larger than the list length."
    if "binary" in pattern:
        return "Common mistakes: wrong middle calculation, infinite loop due to low/high not changing, and forgetting that the list must be sorted."
    if "pandas" in pattern or "data" in pattern:
        return "Common mistakes: misspelled column names, mixing row dictionaries with DataFrames, and forgetting missing values."
    return "Common mistakes: skipping edge cases, not returning the answer, and testing only one example."


def make_interview_example(qa: dict) -> str:
    category = qa.get("category", "")
    q = qa.get("question", "").lower()
    if "variable" in q:
        return "Example: sales = 50000 stores the number 50000 under the name sales, so later you can write profit = sales - cost."
    if "string" in q or "integer" in q or "type" in q:
        return "Example: '500' is text, but 500 is a number. int('500') converts the text into a usable number for calculation."
    if "syntaxerror" in q:
        return "Example: print('Hello) gives SyntaxError because the quote was opened but not closed."
    if "nameerror" in q:
        return "Example: print(total_sales) gives NameError if total_sales was never created earlier."
    if "list" in q:
        return "Example: sales = [100, 200, 300]; sales[0] gives 100 because Python starts counting from 0."
    if "dictionary" in q or "key" in q:
        return "Example: student = {'name': 'Riya', 'marks': 86}; student['marks'] gives 86."
    if "if" in q or "else" in q or "condition" in q:
        return "Example: if rating < 3: print('Follow up') helps flag dissatisfied customers."
    if "loop" in q:
        return "Example: for sale in sales: print(sale) repeats the same action for every sales value."
    if "function" in q:
        return "Example: def profit(revenue, cost): return revenue - cost creates a reusable profit calculator."
    if "pandas" in category.lower() or "dataframe" in q or "groupby" in q:
        return "Example: df.groupby('Product')['Sales'].sum() shows total sales product-wise, similar to a pivot table."
    if "visual" in category.lower() or "chart" in q:
        return "Example: a bar chart compares sales by product, while a line chart shows sales trend across months."
    if "sql" in category.lower() or "join" in q:
        return "Example: SELECT product, SUM(sales) FROM orders GROUP BY product summarizes sales by product."
    if "statistics" in category.lower() or "ml" in category.lower():
        return "Example: mean sales tells the average, while a regression model can predict next month’s sales from past drivers."
    if "business" in category.lower() or "roi" in q or "profit" in q or "revenue" in q:
        return "Example: revenue = units_sold * price; profit = revenue - cost; margin = profit / revenue * 100."
    return "Example: In analytics work, always connect the concept to a table, a calculation, a chart, or a decision."


def make_interview_common_mistake(qa: dict) -> str:
    category = qa.get("category", "")
    q = qa.get("question", "").lower()
    if "error" in category.lower() or "error" in q:
        return "Do not panic after seeing a traceback. Read the last line first, then move to the line number mentioned."
    if "pandas" in category.lower():
        return "Do not guess column names. Print df.columns and check exact spelling, capitalization, and spaces."
    if "visual" in category.lower():
        return "Do not choose charts for decoration. Choose the chart based on the question: comparison, trend, relationship, or distribution."
    if "sql" in category.lower():
        return "Do not forget filters and grouping logic. Wrong WHERE or GROUP BY can change the business conclusion."
    if "statistics" in category.lower() or "ml" in category.lower():
        return "Do not explain metrics mechanically. Always say what the metric means for a decision."
    return "Do not give only a definition. Add a tiny example and one practical use case."


def make_interview_business_connection(qa: dict) -> str:
    category = qa.get("category", "")
    if "python" in category.lower() or "control" in category.lower() or "function" in category.lower():
        return "This matters because managers often need repeatable calculations: revenue, profit, target achievement, ratings, and risk flags."
    if "errors" in category.lower():
        return "This matters because error-reading turns coding from guessing into systematic problem-solving."
    if "pandas" in category.lower():
        return "This matters because most analytics starts with messy tables, filtering, grouping, and summarizing."
    if "visual" in category.lower():
        return "This matters because decision-makers understand patterns faster through clear visuals than raw rows."
    if "sql" in category.lower():
        return "This matters because real organizational data usually lives in databases, not only Excel files."
    if "statistics" in category.lower() or "ml" in category.lower():
        return "This matters because analytics decisions need evidence, uncertainty awareness, and model evaluation."
    return "This matters because analytics should end in a decision, not only a calculation."


def build_interview_spoken_answer(qa: dict) -> str:
    return (
        f"{qa['answer']}\n\n"
        f"For example, {make_interview_example(qa)}\n\n"
        f"A common mistake is: {make_interview_common_mistake(qa)}\n\n"
        f"Business connection: {make_interview_business_connection(qa)}"
    )


def build_interview_export() -> pd.DataFrame:
    rows = []
    for qa in INTERVIEW_BANK:
        row = dict(qa)
        row["example"] = make_interview_example(qa)
        row["common_mistake"] = make_interview_common_mistake(qa)
        row["business_connection"] = make_interview_business_connection(qa)
        row["expanded_answer"] = build_interview_spoken_answer(qa)
        rows.append(row)
    return pd.DataFrame(rows)


def render_coding_ide(problem: dict | None = None, page_prefix: str = "ide") -> None:
    st.markdown("### 🧑‍💻 Code IDE, runner, and debugger")
    callout(
        "concept",
        "How this works",
        "Type code in the editor, run it, read the terminal output, and use the debug interpretation when something breaks. It behaves like a small classroom version of VS Code inside Streamlit.",
    )
    default_code = starter_code_for_problem(problem) if problem else "# Write Python code here\n\ndef greet(name):\n    return f'Hello, {name}'\n\nprint(greet('Python learner'))\n"
    key = f"{page_prefix}_code_editor_{problem['id'] if problem else 'general'}"
    code = st.text_area(
        "Code editor",
        value=st.session_state.get(key, default_code),
        key=key,
        height=360,
        help="Write code here. Use print(...) to display output in the terminal panel.",
    )
    c1, c2, c3 = st.columns([1, 1, 1])
    run_clicked = c1.button("▶ Run code", key=f"{key}_run", use_container_width=True)
    debug_clicked = c2.button("🧯 Debug / interpret", key=f"{key}_debug", use_container_width=True)
    reset_clicked = c3.button("↺ Reset starter", key=f"{key}_reset", use_container_width=True)
    if reset_clicked:
        st.session_state[key] = default_code
        st.rerun()

    if run_clicked or debug_clicked:
        result = run_python_code_safely(code)
        st.markdown("#### Terminal output")
        show_terminal_result(result)
        if debug_clicked:
            st.markdown("#### Debug interpretation")
            if result["ok"]:
                callout("fix", "No Python error found", "The code executed successfully. Now check correctness: compare expected output, test edge cases, and review whether the function returns instead of only printing.")
            else:
                guide = interpret_error_message(result.get("stderr", ""))
                grid_cards([
                    ("Error name", guide["error"]),
                    ("Plain meaning", guide["meaning"]),
                    ("Next fix", guide["action"]),
                ])

    with st.expander("VS Code-style checklist for students", expanded=False):
        st.markdown(
            """
            1. **Read the problem slowly.** Identify input, output, and edge cases.  
            2. **Write logic in comments first.** Do not jump directly to syntax.  
            3. **Code one small part.** Run early; do not wait until the end.  
            4. **When an error appears, read the last line first.** It usually names the issue.  
            5. **Fix one thing at a time.** Run again after each fix.  
            6. **Test normal case + edge case.** Empty list, one item, repeated values, zero, missing value.
            """
        )


def render_enhanced_coding_solution(problem: dict) -> None:
    callout("fix", "Solution idea", problem["answer"])
    callout("concept", "Step-by-step thinking", "Break the problem into input, process, output, and edge cases. The code below follows that exact sequence rather than trying to be clever.")
    st.code(problem["code"], language="python")
    st.markdown("#### Line-by-line explanation")
    render_line_by_line_explanation(problem["code"])
    st.markdown("#### Beginner dry run")
    fn = extract_first_function_name(problem.get("code", "")) or "the function"
    calls = default_test_calls(fn)
    if calls:
        st.code("\n".join(calls[:2]), language="python")
        callout("business", "How to read the dry run", "Run the sample call mentally: write the starting variable values, update them after each loop, and check whether the final return matches the expected output.")
    else:
        callout("business", "How to test", "Create one simple input, one empty or boundary input, and one input with repeated values if the problem allows it.")
    st.markdown("#### Complexity and mistakes")
    grid_cards([
        ("Time and space", complexity_note(problem)),
        ("Common mistakes", common_mistakes_note(problem)),
        ("Revision method", "Hide the solution, rewrite it from memory, run two tests, then explain it aloud in 60 seconds."),
    ])


def page_coding_practice_500() -> None:
    page_header("Coding Practice 500 + IDE", "Original LeetCode-style Python practice problems with hints, detailed explanations, reveal solutions, and a built-in coding workspace.")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Practice problems", len(CODING_BANK))
    col2.metric("Patterns", len({q["pattern"] for q in CODING_BANK}))
    col3.metric("Difficulty levels", len({q["difficulty"] for q in CODING_BANK}))
    col4.metric("IDE", "Built in")

    callout(
        "concept",
        "Practice method",
        "For each problem: understand the pattern, reveal hints one by one, write code in the IDE, run/debug it, then reveal the solution and study the line-by-line explanation.",
    )

    patterns = sorted({q["pattern"] for q in CODING_BANK})
    difficulties = sorted({q["difficulty"] for q in CODING_BANK})
    with st.container(border=True):
        c1, c2, c3 = st.columns([1.2, 1.0, 1.8])
        selected_pattern = c1.selectbox("Pattern", ["All"] + patterns)
        selected_difficulty = c2.selectbox("Difficulty", ["All"] + difficulties)
        search = c3.text_input("Search coding problems", placeholder="Try: sliding window, revenue, list, dictionary")

    filtered = CODING_BANK
    if selected_pattern != "All":
        filtered = [q for q in filtered if q["pattern"] == selected_pattern]
    if selected_difficulty != "All":
        filtered = [q for q in filtered if q["difficulty"] == selected_difficulty]
    filtered = filter_records(filtered, search, ["title", "prompt", "pattern", "difficulty"])

    st.markdown(f"### Showing {len(filtered)} matching problems")
    st.dataframe(pd.DataFrame(filtered)[["id", "difficulty", "pattern", "title"]], use_container_width=True, hide_index=True)

    export_df = pd.DataFrame(CODING_BANK).copy()
    export_df["detailed_revision_method"] = "Read problem → write plain-English plan → code in IDE → run tests → debug → compare with solution → rewrite from memory."
    csv = export_df.drop(columns=["hints"]).to_csv(index=False)
    st.download_button("📥 Download full 500 coding bank as CSV", csv, "coding_practice_500_with_explanations.csv", "text/csv", use_container_width=True)

    if not filtered:
        st.warning("No coding problem matched your filter. Clear search or choose All.")
        return

    selected_id = st.selectbox(
        "Open one coding problem",
        [q["id"] for q in filtered],
        format_func=lambda x: f"#{x:03d} — {next(q['title'] for q in CODING_BANK if q['id'] == x)}",
    )
    problem = next(q for q in CODING_BANK if q["id"] == selected_id)

    with st.container(border=True):
        st.caption(f"Pattern: {problem['pattern']} | Difficulty: {problem['difficulty']} | Problem #{problem['id']:03d}")
        st.markdown(f"### {problem['title']}")
        callout("business", "Problem statement", problem["prompt"])
        callout("note", "Example input/output", problem["input_output"])

        st.markdown("#### Hints: reveal slowly")
        for h_idx, hint in enumerate(problem["hints"], start=1):
            if st.button(f"💡 Reveal hint {h_idx}", key=f"coding_hint_{problem['id']}_{h_idx}"):
                st.session_state[f"coding_hint_state_{problem['id']}_{h_idx}"] = True
            if st.session_state.get(f"coding_hint_state_{problem['id']}_{h_idx}", False):
                st.info(hint)

        user_plan = st.text_area("Write your planned logic in plain English before coding", key=f"coding_plan_{problem['id']}", height=120)
        if user_plan:
            callout("activity", "Good habit", "You wrote the logic first. This is how strong coders avoid random trial-and-error.")

    render_coding_ide(problem, page_prefix="coding_practice")

    with st.container(border=True):
        if st.button("✅ Reveal full answer, explanation, dry run, and common mistakes", key=f"coding_answer_{problem['id']}", use_container_width=True):
            st.session_state[f"coding_answer_state_{problem['id']}"] = True
        if st.session_state.get(f"coding_answer_state_{problem['id']}", False):
            render_enhanced_coding_solution(problem)


def page_interview_questions_500() -> None:
    page_header("Interview Questions 500", "Each answer is expanded with a simple explanation, example, common mistake, and business connection.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Interview Q&A", len(INTERVIEW_BANK))
    col2.metric("Categories", len({q["category"] for q in INTERVIEW_BANK}))
    col3.metric("Levels", len({q["level"] for q in INTERVIEW_BANK}))

    callout(
        "concept",
        "Best answer formula",
        "Do not memorise. Use this order: one-line definition → tiny example → common mistake → business or analytics connection.",
    )

    categories = sorted({q["category"] for q in INTERVIEW_BANK})
    levels = sorted({q["level"] for q in INTERVIEW_BANK})
    with st.container(border=True):
        c1, c2, c3 = st.columns([1.2, 1.1, 1.7])
        selected_category = c1.selectbox("Category", ["All"] + categories)
        selected_level = c2.selectbox("Level", ["All"] + levels)
        search = c3.text_input("Search interview questions", placeholder="Try: Pandas, error, ROI, groupby, overfitting")

    filtered = INTERVIEW_BANK
    if selected_category != "All":
        filtered = [q for q in filtered if q["category"] == selected_category]
    if selected_level != "All":
        filtered = [q for q in filtered if q["level"] == selected_level]
    filtered = filter_records(filtered, search, ["question", "answer", "category", "level"])

    st.markdown(f"### Showing {len(filtered)} matching interview questions")
    st.dataframe(pd.DataFrame(filtered)[["id", "category", "level", "question"]], use_container_width=True, hide_index=True)

    csv = build_interview_export().to_csv(index=False)
    st.download_button("📥 Download full 500 interview Q&A bank with examples as CSV", csv, "interview_questions_500_with_examples.csv", "text/csv", use_container_width=True)

    if not filtered:
        st.warning("No interview question matched your filter. Clear search or choose All.")
        return

    selected_id = st.selectbox(
        "Open one interview question",
        [q["id"] for q in filtered],
        format_func=lambda x: f"#{x:03d} — {next(q['question'] for q in INTERVIEW_BANK if q['id'] == x)[:95]}",
    )
    qa = next(q for q in INTERVIEW_BANK if q["id"] == selected_id)

    with st.container(border=True):
        st.caption(f"Category: {qa['category']} | Level: {qa['level']} | Question #{qa['id']:03d}")
        st.markdown(f"### {qa['question']}")
        st.text_area("Try answering in your own words first", key=f"interview_try_{qa['id']}", placeholder="Write a 3–5 line answer before revealing.", height=120)
        if st.button("✅ Reveal best answer with example", key=f"interview_reveal_{qa['id']}", use_container_width=True):
            st.session_state[f"interview_reveal_state_{qa['id']}"] = True
        if st.session_state.get(f"interview_reveal_state_{qa['id']}", False):
            callout("fix", "Direct answer", qa["answer"])
            callout("concept", "Simple example", make_interview_example(qa))
            callout("error", "Common mistake to avoid", make_interview_common_mistake(qa))
            callout("business", "Business / analytics connection", make_interview_business_connection(qa))
            st.markdown("#### Interview-ready spoken answer")
            st.write(build_interview_spoken_answer(qa))

    st.markdown("### Interview answer formula")
    flow_diagram([
        ("Define", "One-line meaning"),
        ("Example", "Tiny Python/business example"),
        ("Mistake", "Common beginner error"),
        ("Decision", "Why it matters"),
    ])


def page_code_ide_debugger() -> None:
    page_header("Code IDE & Debugger", "A built-in classroom coding workspace for typing, running, debugging, and interpreting Python code.")
    callout(
        "business",
        "Purpose",
        "Students can use this page like a small VS Code lab: write code, run it, see terminal output, read error interpretation, and learn how to fix problems step by step.",
    )
    st.markdown("### Choose a starter template")
    template = st.selectbox(
        "Starter template",
        [
            "Basic function",
            "List loop",
            "Dictionary counting",
            "Pandas mini table",
            "Intentional error practice",
        ],
    )
    templates = {
        "Basic function": "def calculate_profit(revenue, cost):\n    profit = revenue - cost\n    return profit\n\nprint(calculate_profit(100000, 70000))\n",
        "List loop": "sales = [12000, 15000, 18000, 10000]\n\ntotal = 0\nfor value in sales:\n    total += value\n\nprint('Total sales:', total)\nprint('Average sales:', total / len(sales))\n",
        "Dictionary counting": "products = ['Pen', 'Book', 'Pen', 'Bag', 'Book', 'Pen']\n\ncounts = {}\nfor product in products:\n    counts[product] = counts.get(product, 0) + 1\n\nprint(counts)\n",
        "Pandas mini table": "import pandas as pd\n\ndata = {\n    'Product': ['A', 'B', 'C'],\n    'Sales': [12000, 18000, 15000],\n    'Cost': [8000, 12000, 11000]\n}\n\ndf = pd.DataFrame(data)\ndf['Profit'] = df['Sales'] - df['Cost']\nprint(df)\nprint('Total profit:', df['Profit'].sum())\n",
        "Intentional error practice": "sales = [100, 200, 300]\nprint(sales[3])  # Debug this IndexError\n",
    }
    if st.button("Load selected starter", use_container_width=True):
        st.session_state["general_ide_code_editor_general"] = templates[template]
        st.rerun()
    render_coding_ide(None, page_prefix="general_ide")

    st.markdown("### Quick error interpretation guide")
    guide_df = pd.DataFrame([
        {"Error": "SyntaxError", "Meaning": "Python grammar problem", "First fix": "Check quotes, brackets, colons, commas"},
        {"Error": "NameError", "Meaning": "Unknown name", "First fix": "Define variable before use; check spelling"},
        {"Error": "TypeError", "Meaning": "Wrong value type", "First fix": "Check type(value); convert if needed"},
        {"Error": "IndexError", "Meaning": "List position missing", "First fix": "Check len(list) and remember index starts at 0"},
        {"Error": "KeyError", "Meaning": "Dictionary key or DataFrame column missing", "First fix": "Print keys or df.columns"},
        {"Error": "IndentationError", "Meaning": "Spacing problem", "First fix": "Use four spaces inside blocks"},
    ])
    st.dataframe(guide_df, use_container_width=True, hide_index=True)

# -----------------------------------------------------------------------------
# Sidebar and main router
# -----------------------------------------------------------------------------
def sidebar() -> str:
    with st.sidebar:
        st.markdown("# 🐍 Learn Python Easy Way")
        st.caption("Python for PGDM-BDA | Error-first learning")
        st.divider()
        page = st.radio(
            "Navigate",
            [
                "Home",
                "Python Thinking Map",
                "Start from Zero",
                "Variables and Data Types",
                "Strings, Numbers, Booleans",
                "Lists and Dictionaries",
                "Conditions and Loops",
                "Functions",
                "Errors Library",
                "Fix-It Lab",
                "Pandas Tables",
                "Charts and Visual Analytics",
                "Business Cases",
                "Mini Project",
                "Quiz and Revision",
                "Coding Practice 500",
                "Code IDE & Debugger",
                "Interview Questions 500",
                "Learning Roadmap",
                "Practice Workbook",
                "About the Creator",
                "Faculty Notes",
            ],
            label_visibility="collapsed",
        )
        st.divider()
        st.markdown("**Learning rule**")
        st.info("Read the error. Fix one thing. Run again.")
        st.markdown(f"<small>{COPYRIGHT}</small>", unsafe_allow_html=True)
    return page


def main() -> None:
    inject_css()
    page = sidebar()

    if page == "Home":
        page_home()
    elif page == "Python Thinking Map":
        page_python_thinking()
    elif page == "Start from Zero":
        page_start_zero()
    elif page == "Variables and Data Types":
        page_variables_types()
    elif page == "Strings, Numbers, Booleans":
        page_strings_numbers()
    elif page == "Lists and Dictionaries":
        page_collections()
    elif page == "Conditions and Loops":
        page_decisions_loops()
    elif page == "Functions":
        page_functions()
    elif page == "Errors Library":
        page_errors_library()
    elif page == "Fix-It Lab":
        page_fix_it_lab()
    elif page == "Pandas Tables":
        page_pandas()
    elif page == "Charts and Visual Analytics":
        page_charts()
    elif page == "Business Cases":
        page_business_cases()
    elif page == "Mini Project":
        page_project()
    elif page == "Quiz and Revision":
        page_quiz_revision()
    elif page == "Coding Practice 500":
        page_coding_practice_500()
    elif page == "Code IDE & Debugger":
        page_code_ide_debugger()
    elif page == "Interview Questions 500":
        page_interview_questions_500()
    elif page == "Learning Roadmap":
        page_learning_roadmap()
    elif page == "Practice Workbook":
        page_workbook()
    elif page == "About the Creator":
        page_about_creator()
    elif page == "Faculty Notes":
        page_faculty_notes()

    html(f'<div class="footer">{APP_NAME} · {COURSE_NAME} · {FACULTY} · {COPYRIGHT}</div>')


if __name__ == "__main__":
    main()
