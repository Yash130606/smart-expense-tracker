from utils import *
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.progress import track
from rich.align import Align
from rich.text import Text
from halo import Halo
import pyfiglet
import time

# ==============================
# INITIAL SETUP
# ==============================

console = Console()

expenses = load_expenses()


# ==============================
# ANIMATED STARTUP SCREEN
# ==============================

def startup_animation():
    console.clear()

    title = pyfiglet.figlet_format("Expense Tracker")

    console.print(
        f"[bold green]{title}[/bold green]"
    )

    console.print(
        Align.center(
            "[bold cyan]💸 Smart Expense Tracker CLI App[/bold cyan]\n"
        )
    )

    for _ in track(
        range(100),
        description="[green]Loading Application..."
    ):
        time.sleep(0.01)

    time.sleep(0.5)


# ==============================
# MENU UI
# ==============================

def show_menu():
    console.clear()

    title = Panel.fit(
        "[bold green]💸 SMART EXPENSE TRACKER[/bold green]",
        border_style="cyan",
        padding=(1, 5)
    )

    console.print(Align.center(title))
    console.print()

    menu = Table(
        show_header=False,
        box=None,
        padding=(0, 2)
    )

    menu.add_row(
        "[bold green]1.[/bold green]",
        "➕ Add Expense"
    )

    menu.add_row(
        "[bold blue]2.[/bold blue]",
        "📋 View Expenses"
    )

    menu.add_row(
        "[bold magenta]3.[/bold magenta]",
        "💰 Total Spending"
    )

    menu.add_row(
        "[bold yellow]4.[/bold yellow]",
        "📊 Category Summary"
    )

    menu.add_row(
        "[bold red]5.[/bold red]",
        "❌ Delete Expense"
    )

    menu.add_row(
        "[bold cyan]6.[/bold cyan]",
        "🚪 Exit"
    )

    console.print(Align.center(menu))
    console.print()


# ==============================
# LOADING SPINNER
# ==============================

def loading_effect(text="Processing..."):
    spinner = Halo(
        text=text,
        spinner="dots"
    )

    spinner.start()

    time.sleep(1.5)

    spinner.succeed("Done!")


# ==============================
# VIEW EXPENSES TABLE
# ==============================

def rich_view_expenses(expenses):
    console.clear()

    if not expenses:
        console.print(
            "\n[bold red]No expenses found.[/bold red]\n"
        )
        return

    table = Table(
        title="📋 ALL EXPENSES",
        show_lines=True
    )

    table.add_column(
        "No.",
        justify="center",
        style="cyan"
    )

    table.add_column(
        "Category",
        style="green"
    )

    table.add_column(
        "Amount",
        style="yellow"
    )

    table.add_column(
        "Date",
        style="magenta"
    )

    for index, expense in enumerate(expenses, start=1):
        table.add_row(
            str(index),
            expense["category"],
            f"₹{expense['amount']}",
            expense["date"]
        )

    console.print(table)


# ==============================
# TOTAL SPENDING UI
# ==============================

def rich_total(expenses):
    total = sum(
        expense["amount"]
        for expense in expenses
    )

    panel = Panel.fit(
        f"[bold green]💰 Total Spending: ₹{total}[/bold green]",
        border_style="green"
    )

    console.print(panel)


# ==============================
# CATEGORY SUMMARY UI
# ==============================

def rich_category_summary(expenses):
    summary = {}

    for expense in expenses:
        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    table = Table(
        title="📊 CATEGORY SUMMARY",
        show_lines=True
    )

    table.add_column(
        "Category",
        style="cyan"
    )

    table.add_column(
        "Amount",
        style="green"
    )

    for category, amount in summary.items():
        table.add_row(
            category,
            f"₹{amount}"
        )

    console.print(table)


# ==============================
# MAIN PROGRAM
# ==============================

startup_animation()

while True:
    show_menu()

    choice = Prompt.ask(
        "[bold white]Enter your choice[/bold white]"
    )

    # ADD EXPENSE
    if choice == "1":
        console.print(
            "\n[bold green]➕ ADD EXPENSE[/bold green]\n"
        )

        loading_effect("Opening expense form...")

        add_expense(expenses)

        input("\nPress Enter to continue...")

    # VIEW EXPENSES
    elif choice == "2":
        loading_effect("Fetching expenses...")

        rich_view_expenses(expenses)

        input("\nPress Enter to continue...")

    # TOTAL SPENDING
    elif choice == "3":
        loading_effect("Calculating total...")

        rich_total(expenses)

        input("\nPress Enter to continue...")

    # CATEGORY SUMMARY
    elif choice == "4":
        loading_effect("Generating summary...")

        rich_category_summary(expenses)

        input("\nPress Enter to continue...")

    # DELETE EXPENSE
    elif choice == "5":
        loading_effect("Opening delete menu...")

        delete_expense(expenses)

        input("\nPress Enter to continue...")

    # EXIT
    elif choice == "6":
        console.print(
            Panel.fit(
                "[bold cyan]👋 Thank You For Using Expense Tracker![/bold cyan]",
                border_style="cyan"
            )
        )

        break

    # INVALID CHOICE
    else:
        console.print(
            "\n[bold red]❌ Invalid Choice! Try Again.[/bold red]"
        )

        time.sleep(1.5)