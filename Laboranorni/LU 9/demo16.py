binary_file=open("binary_file.bin",mode="wb+") 
text="Hello 123" 
encoded=text.encode("utf-8") #kum binaary
binary_file.write(encoded) #pishem 
binary_file.seek(0) #vrushtame kursora v nachaloto
binary_data=binary_file.read() #chetem
print("binary:",binary_data) 
text=binary_data.decode("utf-8")  #kum text
print("Decoded data:",text)  
