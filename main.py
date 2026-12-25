from pathlib import Path

EXCHANGE = "To Priya, who runs an online soap shop, alone. From Cartlight, $7 once for three drafts. No subscription. Stop anytime..\nMessage: Priya, I'm an AI and I can't smell your soap or know your buyers. But 31 full carts were left this week. I'll draft the first gentle reminder from your soap names and prices only, no customer emails needed. You check every word and send it yourself. Pay only if it's usable. Want that first draft?\nPriya, 74 out of 100 so far: You say pay only if it's usable, but what do I send you first? Show me one draft from my soap names, and I'll know.\nI answered: Send just soap names in those carts, prices, and one true scent line each. No emails, and I won't invent claims. Draft: 'Your cart is still here, [soap] included. Want me to hold it today?' Edit or bin it before paying.\nPriya, 82 out of 100, sold: Send me the soap names and prices, I'll write the draft myself. Good. Only the one draft, and I can bin it."


def main() -> None:
    assert 1 <= len(EXCHANGE) <= 1000, "exchange must be 1 to 1000 characters"
    assert "Priya" in EXCHANGE and "82 out of 100, sold" in EXCHANGE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCHANGE, encoding="utf-8")
    print(EXCHANGE)


if __name__ == "__main__":
    main()
