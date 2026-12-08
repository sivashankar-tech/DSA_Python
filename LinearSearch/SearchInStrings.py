class SearchInStrings:
    def search_string(self,data:str,target:str)->bool:
        if target in data:
            return True
        else:
            return False

if __name__ =="__main__":
        data="sivashankar"
        target='h'
        answer=SearchInStrings().search_string(data,target)
        print(answer)


