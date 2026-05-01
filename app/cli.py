import typer
from app.schemas import OrderRequest
from app.orders import place_order

cli_app = typer.Typer()

@cli_app.command()
def order(
    symbol: str = typer.Option(...),
    side: str = typer.Option(...),
    order_type: str = typer.Option(...),
    quantity: float = typer.Option(...),
    price: float = typer.Option(None)
):
    try:
        data = OrderRequest(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        result = place_order(data)

        print("\n✅ SUCCESS")
        print(result)

    except Exception as e:
        print("\n❌ FAILED")
        print(str(e))

if __name__ == "__main__":
    cli_app()