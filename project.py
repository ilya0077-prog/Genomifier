import re
from collections import Counter
from fpdf import FPDF

def main():

    print('Welcome to Genomifier.py! Request TWO DNA base pairs (A,T,C, and/or G) to see what amount you have in your genome!')

    genome=input('Sequence: ')
    basepair=input('Base Pairs: ')

    parse(basepair)
    genomifier=Genomifier(basepair, genome)

    result(calculate(basepair, genome), basepair)

def parse(basepair):
        if re.search(r'^[ATCG]{2}$', basepair):
            return True
        else:
            raise ValueError

def calculate(basepair, genome):
            if len(genome)<2:
                 return 0.0
            counts=Counter([genome[i:i+2] for i in range(len(genome)-1)])
            raw_count=counts[basepair]
            percentage=round((raw_count/(len(genome)-1))*100,2)
            return percentage

def result(percentage, basepair):
        pdf=FPDF()
        pdf.add_page()
        pdf.set_font('Helvetica', style='B', size=25)
        pdf.set_y(140)
        pdf.set_text_color(0,0,0)
        pdf.set_font('Helvetica', style='B', size=25)
        pdf.cell(w=0,h=10, text=f'Your sequence contains {percentage}% of {basepair}!', align='C')
        pdf.output('Genomifier.pdf')

class Genomifier():
    def __init__(self,basepair,genome,limit=2):
        self.basepair=basepair
        self.genome=genome
        self.limit=limit
        self._amount=0

    @property
    def limit(self):
        return self._limit

    @limit.setter
    def limit(self, limit):
        if limit != 2:
            raise ValueError
        self._limit=limit

if __name__=='__main__':
    main()
