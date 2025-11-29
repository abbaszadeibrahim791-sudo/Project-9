class StringIterator:
    def __init__(self,text,start,end):
        self.text=text
        self.start=start
        self.end=end
    def __iter__(self):
        return self
    def __next__(self):
        if self.start<=self.end:
            value=self.text[self.start]
            self.start+=1
            return value
        else:
            raise StopIteration
letters=StringIterator("Ibrahim",0,4)
for let in letters:
    print(let)




def string_generator(text,start,end):
    while start<=end:
        yield text[start]
        start+=1
gen=string_generator("Ibrahim",0,6)
for let in gen:
    print(let)