import random # importing the random module to use its choice() function for selecting a random quote
def get_motivation():
    # List of motivational quotes
    quotes = [
        "“To play without passion is inexcusable! To play a wrong note is insignificant; to play without passion is inexcusable.” - Ludwig van Beethoven",
        "“Music is the divine way to tell beautiful, poetic things to the heart.” - Pablo Casals",
        "“A wrong note played with the right intention is much to be preferred to the right note played with no soul.” - Fritz Kreisler",
        "“Inspiration is a guest that does not willingly visit the lazy.” - Pyotr Ilyich Tchaikovsky",
        "“Passion is one great force that unleashes creativity, because if you’re passionate about something, then you’re more willing to take risks.” - Yo-Yo Ma",
        "“Music is the shorthand of emotion.” - Leo Tolstoy",
        "“Music is the universal language of mankind.” - Henry Wadsworth Longfellow",
        "“Music is the strongest form of magic.” - Marilyn Manson",
        "“Music is the literature of the heart; it commences where speech ends.” - Alphonse de Lamartine",
        "“Music is the art of thinking with sounds.” - Jules Combarieu",
        "“Music is the mediator between the spiritual and the sensual life.” - Ludwig van Beethoven",
        "“Music is the divine way to tell beautiful, poetic things to the heart.” - Pablo Casals",
        "“The most valuable practice aid is patience.” - Howard Snell",
        "“If you hit a wrong note then make it right by what you play afterwards.” - Joe Pass",
        "“The difference between ordinary and extraordinary is practice.” - Vladimir Horowitz",
        "“Amateurs practice until they get it right; professionals practice until they can't get it wrong.” - Unknown"
    ]

    # Randomly selecting a quote from the quotes list 
    selected_quote = random.choice(quotes)

    # Displaying the selected motivational quote
    print("\nHere's a motivational quote for you:")
    print(selected_quote)