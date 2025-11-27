import random
import json
from colorama import Fore, Style, init
init(autoreset=True)

# open the saved words file
try:
    with open('awon_oro_yoruba.json', 'r', encoding='utf-8') as f:
        awon_oro_yoruba = json.load(f)
except FileNotFoundError:
    awon_oro_yoruba = dict()
awon_leta  = (
    'a', 'à', 'á',
    'e', 'è', 'é',
    'ẹ', 'ẹ̀', 'ẹ́',
    'i', 'ì', 'í',
    'o', 'ò', 'ó',
    'ọ', 'ọ̀', 'ọ́',
    'u', 'ù', 'ú',
    'b', 'd', 'f', 'g', 'gb', 'h', 'j', 'k', 'l', 
    'm', 'n', 'p', 'r', 's', 'ṣ', 't', 'w', 'y'
)

def oro_yoruba (iye_oro):
    """
    Check if a word is a valid Yoruba word.
    """
    print(Fore.BLUE + """\n\nIka Idan Oro Yoruba wo
Mo ma pa awon oro papo fun o lati danwo boya oro ti o ri je oro Yoruba to pe.
Ti o ba ro pe oro naa je oro Yoruba to pe, jowo so itumo re
Ma ma beere lowo re lera lera, te "ita" nigbakugba tobe fe pada si ibeere 
\n\n""")
    

    try:
        iye_oro = int(input(Fore.BLACK + "Kaabo, oro melo lo fe kin danwo loni?: "))
        if iye_oro == 'ita':
            print(Fore.MAGENTA + "O ti jade kuro ninu idanwo naa.")
            return
    except ValueError:
        print(Fore.RED + "Jọwọ tẹ nọmba kan.")
        return
    
    while True:
        oro = random.choices(awon_leta, k=iye_oro)
        oro_titun = ''.join(oro)
        print(f"{Fore.BLUE}\nOro ti mo ro ni: {Fore.YELLOW + oro_titun}")

        se_oroni = input(Fore.CYAN + "Se oro yi je oro Yoruba to pe? (bẹẹni/bẹẹkọ): ").strip().lower()

        if se_oroni == 'ita':
            print(Fore.MAGENTA + "O ti jade kuro ninu idanwo naa.")
            break
        
        if se_oroni in ('bẹẹni', 'beeni'):
            print(Fore.GREEN + "O ṣeun fun idahun rẹ!")
            
            itumo = input(Fore.BLUE + "Jowo so itumo oro yi: ")
            if itumo:
                awon_oro_yoruba[oro_titun] = itumo
                with open('awon_oro_yoruba.json', 'w', encoding='utf-8') as f:
                    json.dump(awon_oro_yoruba, f, ensure_ascii=False, indent=4)
                print(Fore.GREEN + "O ṣeun! Itumo rẹ ti gba.")
        
        elif se_oroni in ('bẹẹkọ', 'beeko'):
            print(Fore.GREEN + "O ṣeun fun idanwo rẹ!")

        else:
            print(Fore.RED + "Jọwọ dahun pẹlu 'bẹẹni' tabi 'bẹẹkọ'.")


        

def ri_awon_oro_yoruba():
    """
    Display the saved Yoruba words and their meanings.
    """
    if awon_oro_yoruba:
        print(Fore.GREEN + "Awon oro Yoruba ti a fipamọ:")
        for oro, itumo in awon_oro_yoruba.items():
            print(f"{oro}: {itumo}")
    else:
        print(Fore.RED + "Ko si oro Yoruba ti a fipamọ.")


def main():
    while True:
        print(Fore.BLUE + "\nEka eto idanwo oro Yoruba")
        print(Fore.BLUE + "1. Danwo oro Yoruba")
        print(Fore.BLUE + "2. Ri awon oro Yoruba ti a fipamọ")
        print(Fore.BLUE + "3. Jade")
        
        yan = input(Fore.CYAN + "\nJowo yan aṣayan kan (1-3): ").strip()
        
        if yan == '1':
            oro_yoruba(0)
        elif yan == '2':
            ri_awon_oro_yoruba()
        elif yan == '3':
            print(Fore.RED + "O dabọ!")
            break
        else:
            print(Fore.RED + "Aṣayan ti ko tọ. Jọwọ gbiyanju lẹẹkansi.")
            
if __name__ == "__main__":
    main()