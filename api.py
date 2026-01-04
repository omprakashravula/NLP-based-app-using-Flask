import paralleldots
paralleldots.set_api_key('IH4OCcC3pwUFU6jRcoyzug4ShpopFEtpLFigQEZlmmk')
def ner(text):
    ner=paralleldots.ner(text)
    return ner