from Utilities.BaseClass import BaseClass
from PageObjects.Home import Home
import openpyxl

class Test_four(BaseClass):
    def test_advanceSearch(self):
        homeObj = Home(self.driver)
        loggerObj = self.logsMethod()
        list1 = homeObj.advanceSearch()
        movieReturned=[]
        for i in list1:
            movieReturned.append(i.text)

        excel=openpyxl.load_workbook("C:\\Users\\pratiyuk\\MovieList.xlsx")
        sheet=excel.active

        for j in range(0,len(movieReturned)):
            sheet.cell(row=j+2,column=10).value=movieReturned[j]
            loggerObj.info(movieReturned[j])

        excel.save("C:\\Users\\pratiyuk\\MovieList.xlsx")
        print("All Done")