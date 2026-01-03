#webbaseloader 
from langchain_community.document_loaders import WebBaseLoader

targeturl=""
loader=WebBaseLoader(targeturl)
rawdocuments=loader.load() 

with open("urliçerik.txt","w",encoding="utf-8")as file:
    file.write(rawdocuments[0].page_content)
print("işlem tamamlandı")

print(rawdocuments[0].metadata)

#-----------------------------------------------------------------------------------------------

#pypdfloader
from langchain_community.document_loaders import PyPDFLoader

filepath = ""
loader = PyPDFLoader(filepath)

pages = loader.load()
print(pages[39].page_content)


filepath = ""
loader=PyPDFLoader(filepath,extract_images=True)
pages=loader.load()
print(pages[6].page_content)
#-----------------------------------------------------------------------------------------------

#unstructuredexcelloader

from langchain_community.document_loaders import UnstructuredExcelLoader
filepath = ""
loader=UnstructuredExcelLoader(filepath,mode="elements")

docs=loader.load()
excelcontent=docs[0].metadata["text_as_html"]
with open("excel.html","w",encoding="utf-8") as file:
    file.write(excelcontent)
