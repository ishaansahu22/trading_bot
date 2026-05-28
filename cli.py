import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from bot.orders import place_order

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

@app.command()
def trade(
    symbol: str = typer.Option(..., prompt=True, help="Trading pair (e.g., BTCUSDT)"),
    side: str = typer.Option(..., prompt="Side (BUY/SELL)", help="BUY or SELL"),
    order_type: str = typer.Option(..., prompt="Order Type (MARKET/LIMIT)", help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., prompt=True, help="Amount to trade"),
    price: float = typer.Option(None, help="Required if order type is LIMIT")
):
    """Place a new order on Binance Futures Testnet."""
    
    # Interactively prompt for price if it's a LIMIT order but wasn't provided
    if order_type.upper() == "LIMIT" and price is None:
        price = typer.prompt("Price", type=float)

    # Display Order Summary using Rich
    console.print(Panel.fit(
        f"[bold cyan]Order Request Summary[/bold cyan]\n"
        f"Symbol: [yellow]{symbol.upper()}[/yellow]\n"
        f"Side: [green if side.upper() == 'BUY' else 'red']{side.upper()}[/]\n"
        f"Type: {order_type.upper()}\n"
        f"Quantity: {quantity}\n"
        f"Price: {price if price else 'N/A'}",
        title="Confirm Details"
    ))

    # Ask for user confirmation before executing
    confirm = typer.confirm("Do you want to proceed with this order?")
    if not confirm:
        console.print("[bold red]Order cancelled by user.[/bold red]")
        raise typer.Exit()

    # Show a loading spinner while waiting for the API response
    with console.status("[bold green]Sending order to Binance...", spinner="dots"):
        try:
            response = place_order(symbol, side, order_type, quantity, price)
            
            # Build and print a Success Table
            table = Table(title="Order Response Details", show_header=True, header_style="bold magenta")
            table.add_column("Order ID", style="cyan")
            table.add_column("Status", style="green")
            table.add_column("Executed Qty")
            table.add_column("Avg Price")

            table.add_row(
                str(response.get("orderId", "N/A")),
                str(response.get("status", "N/A")),
                str(response.get("executedQty", "0")),
                str(response.get("avgPrice", "0"))
            )
            
            console.print("\n[bold green]✅ Order placed successfully![/bold green]")
            console.print(table)
            console.print("Check [bold]trading_bot.log[/bold] for raw API logs.")

        except Exception as e:
            console.print(f"\n[bold red]❌ Order Failed:[/bold red] {str(e)}")
            console.print("Check [bold]trading_bot.log[/bold] for detailed error traces.")
            raise typer.Exit(1)

if __name__ == "__main__":
    app()