import pandas as pd
import numpy as np
import json

def open_json_simple(file_path):
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data

def attach_expense_macrocategories(merchant_raw):
    if not isinstance(merchant_raw, str):
        return "Other"
        
    m = " ".join(merchant_raw.split()).upper()
    # Clean encoding artifacts for Swiss/Italian characters
    m = m.replace('Ãœ', 'Ü').replace('Ã„', 'Ä').replace('Ã©', 'É').replace('Ã‰', 'É').replace('Ã', 'À')
    
    # 1. FINANCIAL & OFFICIAL
    if any(kw in m for kw in [
        "TRASFERIMENTO", "TRANSFER", "PAGOPA", "SENT TO","SENT MONEY TO", "PAYMENT FROM", 
        "TOP-UP", "CASH WITHDRAWAL", "MINISTRY OF HOME", "VISA2EGYPT", "REGIE PRO",
        "ADF PRINCIPAL", "DEBIT MOBILE BANKING: REVOLUT", "CREDIT ORIGINATOR: MICHELE ATZENI", "WITHDRAWAL","BINANCE"
    ]):
        return "Financial"
    
    if any(kw in m for kw in [
        "CONVERTED", "EXCHANGED"
    ]):
        return "FOREX"
    
    if any(kw in m for kw in [
        "WISE CHARGES","SUPPL. CHF ALL'ESTERO"
    ]):
        return "Fees"
    
    
    if any(kw in m for kw in [
        "PAYROLL", "DIRECT DEP", "ECHECKPAY"
    ]):
        return "Salary"
    
    if any(kw in m for kw in [
        "WIKIMEDIA"
    ]):
        return "Donations"
    
    if any(kw in m for kw in [
        "HELSANA", "PHARM", "APOTHEKE", "AMAVITA",
    ]):
        return "Health"
    
    if any(kw in m for kw in [
        "TERZOAUBERG"
    ]):
        return "Third_pillar"
    
    if any(kw in m for kw in [
        "DEBIT TWINT", "CREDIT TWINT"
    ]):
        if any(kw in m for kw in ["+41"]):
            return "TWINT_to_private"

    if any(kw in m for kw in [
        "DEBIT STANDING ORDER", "DER STADT ZÜRICH "
    ]):
        return "Rent_and_house_maintenance"
    
    # 2. TRANSPORTATION & TRAVEL
    if any(kw in m for kw in [
        "SBB", "CFF", "FFS", "UBER", "TRENITALIA", "FLIXBUS", "ATAC", "VBZ", "GTT", 
        "ATM - AZIENDA", "MTA", "TRANSLINK", "TRANSPORT FOR LONDON", "SITBUS", 
        "PRESTIA", "KEOLIS", "KINKINITSU", "VERKEHRSBETRIEBE", "AREAS MARSEILLE",
        "AIRBNB", "BOOKING.COM", "HOTEL", "HOSTELLING", "BED BREAKFAST", "MONOTEL",
        "BASE FIUMICINO", "VILLAGGIO CAMPING", "DROPTICKET", "TREKKSOFT", "STATE PARK",
        "EASYJET", "RYANAIR", "SWISS", "LUFTHANSA", "SNCF", "SIXT", "TAXI", "CURRERI VIAGGI",
        "AUTOBUS DE MONACO", "GRUPPO TORINESE TRASPORTI", "ITALIAN STATE RAILWAYS",
        "KLOOK", "GO2ANDAMAN", "MALPENSA AIRPORT", "P.TA GENOVA M2", "NOLEGGIO CENTRALE",
        "APT LIVIGNO", "AUTOSTRADE", "CASSIS PARCS AUTO", "PARKING","USCUSTOMS", "BAREFOOT", "CATHAY", "VIAGGI", "AEREA"
        
    ]):
        return "Transportation_and_Travel"
    
    # 2. TRANSPORTATION & TRAVEL
    if any(kw in m for kw in [
        "CITY SUITES","ECPAY", "THE REVOLUTION HOTEL"
    ]):
        return "Work_Travel"

    # 3. GROCERIES, KIOSKS & DUTY FREE
    if any(kw in m for kw in [
        "COOP", "MIGROS", "LIDL", "ALDI", "DENNER", "CONAD", "CARREFOUR", "PAM", 
        "SUPERMERCATI", "SUPERPAN", "ALIMA", "MD", "EUROSPIN", "WHOLE FOODS", 
        "TRADER JOE", "SUNRISE MART", "U KIOSK", "HASSANI KIOSK", "RELAY", "TABAC", 
        "NEW CITY SHOP", "SU SHOP", "TIAN TIAN MARKET", "BOTTEGA DEI SAPORI",
        "7-ELEVEN", "DUTY FREE", "AELIA", "MONOPRIX", "GRAND FRAIS", "NONNA ISA", 
        "K-KIOSK", "GOTHAM NEWS", "NIZAM NEWS", "HUDSON", "IPERGALLIMARKET", "CENTRAL SHOP", "RADIKAL", 
        "ALIMENTARI"
    ]):
        return "Groceries"

    # 4. DINING, BARS & CAFES
    if any(kw in m for kw in [
        "RESTAURANT", "RISTORANTE", "OSTERIA", "TRATTORIA", "PIZZA", "PIZZERIA", "BAR", 
        "CAFÉ", "CAFE", "CAFÃ‰", "PUB", "GELATERIA", "BISTRO", "BAKERY", "BURGER", 
        "RAMEN", "SUSHI", "HILTL", "TIBITS", "VICAFE", "STARBUCKS", "MCDONALD", 
        "FIVE GUYS", "WENDY'S", "SUBWAY", "SUMUP", "TRIPE SOCIETA", "MY CHEF", 
        "BOLOGNA", "SAIGON", "CO CHIN CHIN", "UMAMIDO", "KITSUNE", "ACHI", "BABU'S", 
        "JOSEF", "LINDE OBERSTRASS", "WADEL", "LUIGIA", "CHEY PIPO", "BAO", 
        "MUMBO DJANGO", "THE ALEHOUSE", "AMBOSS RAMPE", "HAFENKNEIPE", "LINDENTREFF",
        "ALEHOUSE", "AREA FOUR", "AUTOGRILL", "BUNS FROM HOME", "BUSTERS COFFEE", 
        "BUTTERMILK & BOURBON", "CARTEL BURRITO", "CLOVER FOOD LAB", "COCCODI",
        "CON GUSTO", "DA CESARE", "DIVIN PORCELLO", "FARINA D'ORO", "FORNO DA MILVIO",
        "FRESCO", "GILDAS CASA", "IL GALLO D ORO", "LA TAERNE", "LA PICCOLA PIZZETTA",
        "LOS TACOS", "MAISON ANTOINE", "NORDSEE", "PRET", "ROSSOPOMODORO", "SPONTINI",
        "SWEETGREEN", "WESLEY'S KITCHEN", "WOOSABI", "DIECI", "ILLY", "MARKTLÜCKE",
        "BRAUEREI", "TRIBAUN", "LAMPLIGHTER", "TIME OUT MARKET", "BUFFET EXPRESS","FOCACCERIA","COCO BEACH",
        "LOCALINO","TOKI","CUMBIDU","PARADIES","GIOIA E GUSTO","LOCANDA","MIRAGE","TUT VIN","DELIZIA DEI SAPORI","CHIOSCO NOTTERI","COTE DE BOEUF","PANARGIOLAS","CAGETTE", "PEPE ROSA", "VIA OSTARIA", "BOUCHON BAT ARGE", "SD LAJARES", "OTIUM", "VIA DEI SERPENTI", "CASA DE PINCHOS Y TAPAS", "GRILL DES HAL", "CANTINE VANCHIGLIA", "STEINBOCK", "LOCH NESS", "GIROTONDO", "RE FRITTO ITALIA", "TAVERNE", "MAI DIRE MAI", "RISTORANTE"
    ]):
        return "Dining_and_bars"

    # 5. WORK LUNCH & UNIVERSITY
    if any(kw in m for kw in [
        "NOVAE", "CERN", "UZH", "IRCHEL", "MENSA", "UNIVERSIT", "MIT DINING", 
        "TONI AREAL", "NORTHEASTERN", "LUNA ACADEMY", "FOYER R SCHUMAN"
    ]):
        return "Work_lunch"

    # 6. SHOPPING & RETAIL
    if any(kw in m for kw in [
        "AMAZON", "DECATHLON", "IKEA", "DIGITEC", "GALAXUS", "BRACK", "H&M", "C&A", 
        "TARGET", "MUJI", "FURLA", "CALZEDONIA", "DOSENBACH", "SØSTRENE GRENE", 
        "LEGO", "MEDIA MARKT", "ZUMSTEIN", "KYOTO PORTA", "DAIKOKU", "TRONY", 
        "WADEL MEGASTORE", "OVS", "CISALFA", "THUN", "SHIMIZU SEITOUSHO", "OUTLET", 
        "RADIKAL LIQUIDATIONEN", "MISTER MINIT", "DRUKZO", "GLOBUS", "BRICO", 
        "CENTURY 21", "OTTO'S", "OXFAM", "GIOIELLERIA", "LE VELE MILLENNIUM", "MACYS","MACY","PERSPEKTIVA","SECONDA NOVITA","BERTOLA", "DOWNTOWN", "LE VINTAGE", "VIALE MARCONI", "GRANDE MAGAZZINO"
    ]):
        return "Shopping"
    
    if any(kw in m for kw in [
        "FRANCO LOCCHE","GRUPPO COLLU","GIOELLERIA ARTISTICA","AREA X"
    ]):
        return "Wedding"

    # 7. CULTURE, EDUCATION & ENTERTAINMENT
    if any(kw in m for kw in [
        "MUSEUM", "MUSEI", "ZOO", "FILM", "KINO", "THEATER", "STEAM", "OPENAI", 
        "DISNEY", "CRUNCHYROLL", "JUCKER FARM", "STRANDBAD", "AQUAGRANDA", 
        "LIBRERIA", "FELTRINELLI", "GIUNTI", "STRAND BOOK STORE", "BRATTLE BOOK", 
        "MFA BOSTON", "A TUTTO VOLUME", "ECPAY BOOK", "WANDERLOG", "YOUCINEMA",
        "BOWLING", "ARTETMAT", "OCCULTISM", "SAMIGO AMUSEMENT"
    ]):
        return "Culture_and_education"

    # 8. SERVICES & HEALTH
    if any(kw in m for kw in [
        "POST CH", "DIE POST", "SUNRISE", "NORDVPN", 
        "INFOCERT", "BARBER", "PRONTOPHOT", "COPYPRINT", "TIM RETAIL", "REGINA SRL",
        "FARMACIA", "4 EYES", "HAUSAMMANN", "BOOTS", 'SALT',"STADT", "NORDVPN", "INFORMATICA", "CINEMA"
    ]):
        return "Services"

    # 9. AUTOMOTIVE (GAS/TOLLS)
    if any(kw in m for kw in [
        "ESSO", "TAMOIL", "Q8", "SOCAR", "ITALIANA PETROLI", "DISTRIBUTORE", "AGIP", "SHELL", "ENI"
    ]):
        return "Automotive_and_Gas"
    

        
    return "Other"

def _load_file_list_for_UBS(file_list):
    return pd.concat([pd.read_csv(ifile, sep=';', thousands="'", encoding='latin1',skiprows=1) for ifile in file_list])

def _load_file_list_for_ZKB(file_list):
    return pd.concat([pd.read_csv(ifile, sep=';', thousands="'") for ifile in file_list])

def _load_file_list_for_WISE(file_list):
    return pd.concat([pd.read_csv(ifile, sep=',', thousands="'") for ifile in file_list])

def _load_file_list_for_REV(file_list):
    return pd.concat([pd.read_csv(ifile, sep=',', thousands="'") for ifile in file_list])

def _load_file_list_for_401K(file_list):
    return pd.concat([pd.read_csv(ifile, sep=',', thousands=",",skiprows=3) for ifile in file_list])

def _load_file_list_for_vested(file_list):
    return pd.concat([pd.read_csv(ifile) for ifile in file_list])

def _load_file_list_for_BANCO(file_list):
    return pd.concat([pd.read_csv(ifile) for ifile in file_list])

def _load_file_list_for_VIAC(file_list):
    df_list = []
    for ifile in file_list:
        df1_ = pd.concat([pd.DataFrame([idict]) for idict in open_json_simple(ifile)['dailyWealth'] ]).rename(columns={'date': 'Datetime', 'value': 'Balance'})
        # df2_ = pd.concat([pd.DataFrame([idict]) for idict in open_json_simple(ifile)['dailyInvestedAmounts'] ]).rename(columns={'date': 'Datetime', 'value': 'Contribution'})
        # idf = pd.merge(df1_, df2_, on='Datetime')
        df_list.append(df1_)
    return pd.concat(df_list)

def _load_file_list_for_stocks(file_list):
    return pd.concat([pd.read_csv(ifile, sep=',', thousands="'") for ifile in file_list])

def _uniformize_df_for_UBS(df_original):
    #['Date', 'Description', 'Amount', 'Currency', 'Balance']
    ubs_map = {
        # 'Numero di conto', 
        # 'Numero carta', 
        # 'Titolare di conto/carta',
        'Data di acquisto': 'Datetime',  
        'Testo della contabilizzazione': 'Description',
        # 'Settore',
        # 'Importo': "Amount",
        # 'Moneta originale': 'Currency', 
        # 'Corso', 
        'Moneta': 'Currency', 
        # 'Addebito',
        # 'Accredito', 
        # 'Contab.'
    }
    df_original = df_original[df_original['Data di acquisto'].notna()]
    df_original.fillna(0, inplace=True)
    df = df_original[list(ubs_map.keys())].rename(columns=ubs_map)
    df['Source'] = 'UBS'
    df['Status'] = 'COMPLETED'
    df['Description'] = df_original['Testo della contabilizzazione'].astype(str) + df_original['Settore'].astype(str)
    df['Amount'] = df_original['Accredito'] - df_original['Addebito']
    df['Balance'] = df_original['Accredito'] * 0
    df['Category'] = df['Description'].apply(attach_expense_macrocategories)
    df['Datetime'] = pd.to_datetime(df['Datetime'], format='mixed')    
    return df.sort_values('Datetime')

def _uniformize_df_for_ZKB(df_original):
    zkb_map = {
        'Date': 'Datetime',  
        'Booking text': 'Description',
        'Curr': 'Currency', 
        # 'Amount details': "Amount",
        # 'ZKB reference',
        # 'Reference number',
        # 'Debit CHF', 'Credit CHF', 'Value date',
        'Balance CHF': "Balance",
        # 'Payment purpose', 'Details
    }
    df_original = df_original[df_original['Date'].notna()]
    df_original.fillna(0, inplace=True)
    df = df_original[list(zkb_map.keys())].rename(columns=zkb_map)
    df['Description'] = df_original['Booking text'].astype(str) + df_original['Payment purpose'].astype(str)
    df['Source'] = 'ZKB'
    df['Status'] = 'COMPLETED'
    df['Currency'] = 'CHF'
    df['Amount'] = df_original['Credit CHF'] - df_original['Debit CHF']
    df['Category'] = df['Description'].apply(attach_expense_macrocategories)
    df['Datetime'] = pd.to_datetime(df['Datetime'])    
    return df.sort_values('Datetime')

def _uniformize_df_for_WISE(df_original):
    wise_map = {
        # 'TransferWise ID': 'ID', 
        # 'Date', 
        'Date Time': 'Datetime', 
        'Amount': "Amount", 
        'Currency': 'Currency',
        'Description': 'Description', 
        # 'Payment Reference',
        'Running Balance': "Balance", 
        # 'Exchange From',
        # 'Exchange To', 
        # 'Exchange Rate', 
        # 'Payer Name', 
        # 'Payee Name',
        # 'Payee Account Number', 
        # 'Merchant', 
        # 'Card Last Four Digits',
        # 'Card Holder Full Name', 
        # 'Attachment', 
        # 'Note', 
        'Total fees': "Fee",
        # 'Exchange To Amount', 
        'Transaction Type': "Type",
        # 'Transaction Details Type'
    }
    df_original = df_original[df_original['Date Time'].notna()]
    df_original.fillna(0, inplace=True)
    df = df_original[list(wise_map.keys())].rename(columns=wise_map)
    df['Source'] = 'WISE'
    df['Status'] = 'COMPLETED'
    df['Category'] = df['Description'].apply(attach_expense_macrocategories)
    df['Datetime'] = pd.to_datetime(df['Datetime'], format='mixed')    
    return df.sort_values('Datetime')

def _uniformize_df_for_REV(df_original):
    # 2. Define Revolut Mapping
    revo_map = {
        'Type': "Type", 
        # 'Product', 
        'Started Date': 'Datetime', 
        # 'Completed Date', 
        'Description': 'Description',
        'Amount': "Amount", 
        'Fee': "Fee", 
        'Currency': 'Currency', 
        'State': "Status", 
        'Balance': "Balance"
    }
    df_original = df_original[df_original['Started Date'].notna()]
    df_original.fillna(0, inplace=True)
    df = df_original[list(revo_map.keys())].rename(columns=revo_map)
    df['Source'] = 'REVOLUT'
    df['Status'] = 'COMPLETED'
    df['Category'] = df['Description'].apply(attach_expense_macrocategories)
    df['Datetime'] = pd.to_datetime(df['Datetime'], format='mixed')    
    return df.sort_values('Datetime')

def _uniformize_df_for_401K(df_original, df_stocks):
    k401_map = {
        'Date': 'Datetime', 'Investment': 'Investment', 'Transaction Type': 'Type', 'Amount': 'Amount', 
        'Shares/Unit': 'Shares', 
    }
    # 2. Define 401K Mapping
    df_original = df_original[df_original['Date'].notna()]
    df_original.fillna(0, inplace=True)
    df = df_original[list(k401_map.keys())].rename(columns=k401_map)
    df['Datetime'] = pd.to_datetime(df['Datetime'])    
    df = df.sort_values('Datetime')
    df['Currency'] = 'USD'
    df['Source'] = '401K'
    df['Balance_Shares'] = df['Shares'].cumsum()
    
    # df_stocks['Date'] = pd.to_datetime(df_stocks['Date'])    
    # df_stocks = df_stocks.sort_values('Date')
    # df = pd.merge_asof(
    #         df, 
    #         df_stocks[['Date', 'Close/Last']], 
    #         left_on='Datetime', 
    #         right_on='Date', 
    #         direction='backward'  # Finds the last available price on or before the transaction
    #     )
    # Rename the column for clarity
    df = df.rename(columns={'Close/Last': 'Stock_Price'})
    # The value of the specific shares bought in that transaction
    df['Stock_Price'] = df['Amount'].astype(float) / df['Shares']
    # The total value of your entire portfolio at that point in time
    df['Balance'] = df['Balance_Shares'] * df['Stock_Price']
    return df.sort_values('Datetime')

def _uniformize_df_for_VIAC(df_original):
    df = df_original.copy()
    df['Source'] = "VIAC"
    df['Currency'] = "CHF"
    df['Datetime'] = pd.to_datetime(df['Datetime'])    
    return df.sort_values('Datetime')

def _uniformize_df_for_vested(df_original):
    df = df_original.copy()
    df['Source'] = "Vested"
    df['Currency'] = "CHF"
    df['Datetime'] = pd.to_datetime(df['Datetime'])    
    return df.sort_values('Datetime')

def _uniformize_df_for_BANCO(df_original):
    df = df_original.copy()
    df['Source'] = "BANCO"
    df['Currency'] = "EUR"
    df['Datetime'] = pd.to_datetime(df['Datetime'])    
    return df.sort_values('Datetime')

class AccountSavings:
    def __init__(self, source):
        # The standardized schema for our analysis
        self.source = source
        self.columns = ['Date', 'Description', 'Amount', 'Currency', 'Balance']
        
    def load_file_list(self, file_list):
        """Loads a CSV and automatically detects which transformation to use."""
        if self.source=='UBS':
            df = _load_file_list_for_UBS(file_list)
        elif self.source=='ZKB':
            df = _load_file_list_for_ZKB(file_list)
        elif self.source=='WISE':
            df = _load_file_list_for_WISE(file_list)
        elif self.source=='REVOLUT':
           df = _load_file_list_for_REV(file_list)
        elif self.source=='BANCO':
           df = _load_file_list_for_BANCO(file_list)
        else:
            raise RuntimeError()  
        print(f"Successfully loaded {file_list}")
        self.df_original = df
        self.df = self._uniformize_df(df, self.source)
    
    def get_original_df(self):
        return self.df_original
    
    def get_uniformized_df(self):
        return self.df
    
    def _uniformize_df(self, df_original, source):
        if source=='UBS':
            df = _uniformize_df_for_UBS(df_original)
        elif source=='ZKB':
            df = _uniformize_df_for_ZKB(df_original)
        elif source=='WISE':
            df = _uniformize_df_for_WISE(df_original)
        elif source=='REVOLUT':
            df = _uniformize_df_for_REV(df_original)
        elif source=='BANCO':
            df = _uniformize_df_for_BANCO(df_original)
        else:
            raise RuntimeError()  
        return df
    
    def get_montly_breakdown():
        pass
    
class SecondPillar:
    def __init__(self, source):
        # The standardized schema for our analysis
        self.source = source
        self.columns = ['Date', 'Investment', 'Transaction Type', 'Amount', 'Shares/Unit']
        self.stocks_datasets = _load_file_list_for_stocks(['./stocks/VTTSX.csv'])
        
    def load_file_list(self, file_list):
        """Loads a CSV and automatically detects which transformation to use."""
        if self.source=='401K':
            df = _load_file_list_for_401K(file_list)
        elif self.source=='Vested':
            df = _load_file_list_for_vested(file_list)
        else:
            raise RuntimeError()  
        print(f"Successfully loaded {file_list}")
        self.df_original = df
        self.df = self._uniformize_df(df, self.source)
    
    def get_original_df(self):
        return self.df_original
    
    def get_uniformized_df(self):
        return self.df
    
    def _uniformize_df(self, df_original, source):
        if source=='401K':
            df = _uniformize_df_for_401K(df_original, self.stocks_datasets)
        elif source=='Vested':
            df = _uniformize_df_for_vested(df_original)
        else:
            raise RuntimeError()  
        return df
    
class ThirdPillar:
    def __init__(self, source):
        # The standardized schema for our analysis
        self.source = source
        self.columns = ['Date', 'Investment', 'Transaction Type', 'Amount', 'Shares/Unit']
        
    def load_file_list(self, file_list):
        """Loads a CSV and automatically detects which transformation to use."""
        if self.source=='VIAC':
            df = _load_file_list_for_VIAC(file_list)
        else:
            raise RuntimeError()  
        print(f"Successfully loaded {file_list}")
        self.df_original = df
        self.df = self._uniformize_df(df, self.source)
    
    def get_original_df(self):
        return self.df_original
    
    def get_uniformized_df(self):
        return self.df
    
    def _uniformize_df(self, df_original, source):
        if source=='VIAC':
            df = _uniformize_df_for_VIAC(df_original)
        else:
            raise RuntimeError()  
        return df
    
if __name__ == '__main__':
    
    ubs_file_list = ['./data/ubs_prepaid_transactions23.csv',
                     './data/ubs_prepaid_transactions25.csv',
                     './data/ubs_prepaid_transactions25.csv']
    ubs = AccountSavings("UBS")  
    ubs.load_file_list(ubs_file_list)
    dfubs = ubs.get_uniformized_df()
    
    zkb_file_list = ['./data/zkb.csv']
    zkb = AccountSavings("ZKB")  
    zkb.load_file_list(zkb_file_list)
    dfzkb = zkb.get_uniformized_df()

    wise_file_list = ['./data/wise_USD.csv','./data/wise_EUR.csv','./data/wise_CHF.csv']
    wise = AccountSavings("WISE")  
    wise.load_file_list(wise_file_list)
    dfwise = wise.get_uniformized_df()

    rev_file_list = ["./data/revolut_chf.csv","./data/revolut_eur.csv"]
    rev = AccountSavings("REVOLUT")  
    rev.load_file_list(rev_file_list)
    dfrev = rev.get_uniformized_df()
    
    # Second Pillars
    k401_file_list = ['./data/401k.csv']
    k401 = SecondPillar("401K")  
    k401.load_file_list(k401_file_list)
    dfk401 = k401.get_uniformized_df()    
    
    # Second Pillars
    viac_file_list = ['./stocks/viac.json']
    viac = ThirdPillar("VIAC")  
    viac.load_file_list(viac_file_list)
    
    print("BALLZ!")