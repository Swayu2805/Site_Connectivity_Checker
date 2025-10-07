import urllib.request as urllib

def main(url):
    print("Checing Connectivity ")
    
    response = urllib.urlopen(url)
    print("Connected to",url,"Successfully")
    print("The Response code was:",response.getcode())
    
print("CONNECTIVITY CHECKER PROGRAM")
input_url = input("Input The url of the site you want to check: ")

main(input_url)