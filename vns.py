print("Varanasi")
temple = (
    "Kashi Vishwanath Temple",
    "Kaal Bhairav Temple",
    "Annapurna Devi Temple",
    "Sankat Mochan Hanuman Temple",
    "Durga Kund Temple",
)

ghat = (
    "Assi Ghat",
    "Dashashwamedh Ghat",
    "Manikarnika Ghat",
    "Panchganga Ghat",
    "Chet Singh Ghat",
)

enter = input("Enter ghat/temple: ").lower().strip()

if enter == "ghat":
    print(ghat)
elif enter == "temple":
    print(temple)
else:
    print("Not found")
