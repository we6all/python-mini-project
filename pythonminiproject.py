import wx
from datetime import date, datetime 
import sys

def _days_in_month(month, year):
    
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            return 29
        else:
            return 28
    return 0 

def _get(text):
    
    if len(text) != 10 or text[2] != '-' or text[5] != '-':
        return (False, "Use DD-MM-YYYY format.")

    dd_str = text[0:2]
    mm_str = text[3:5]
    yyyy_str = text[6:10]

    if not (dd_str.isdigit() and mm_str.isdigit() and yyyy_str.isdigit()):
        return (False, "Date parts must be numbers.")

    dd = int(dd_str)
    mm = int(mm_str)
    yyyy = int(yyyy_str)
    
    if not (1 <= mm <= 12):
        return (False, "Month must be between 01 and 12.")
    
    if yyyy < 1:
        return (False, "Year must be a positive number.")

    max_days = _days_in_month(mm, yyyy)
    
    if not (1 <= dd <= max_days):
        return (False, f"Day {dd} is invalid for month {mm} in year {yyyy}.")
    
    result_date = date(yyyy, mm, dd)
    return (True, result_date)

# =======================================================================
# --- Tab 1: Day of the Week Calculator ---
# =======================================================================
class DayPanel(wx.Panel):
    """Panel for Day of the Week calculation."""
    def __init__(self, par):
        wx.Panel.__init__(self, par)
        
        main = wx.BoxSizer(wx.VERTICAL)
        
        text = wx.StaticText(self, label="Date (DD-MM-YYYY):")
        self.pick = wx.TextCtrl(self, size=(150, -1))
        self.pick.SetValue(date.today().strftime("%d-%m-%Y")) 

        button = wx.Button(self, label="Get Day")
        self.Bind(wx.EVT_BUTTON, self.calc, button)
        
        self.res = wx.StaticText(self, label="Result: ")
        
        input = wx.BoxSizer(wx.HORIZONTAL)
        input.Add(text, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 5)
        input.Add(self.pick, 0, wx.ALL, 5)

        main.Add(input, 0, wx.ALL, 5)
        main.Add(button, 0, wx.ALL | wx.EXPAND, 10)
        main.Add(self.res, 0, wx.ALL, 10)
        
        self.SetSizer(main)

    def calc(self, evt):
        """Performs the Day of Week calculation, using if/else for validation and tense."""
        is_valid, result = _get(self.pick.GetValue())

        if is_valid:
            data = result
            now = date.today() 
            
            name = data.strftime("%A")
            form = data.strftime("%d-%m-%Y")
            
            if data > now:
            
                tense = "will be a"
            elif data == now:
            
                tense = "is a"
            else:
            
                tense = "was a"
            
            self.res.SetLabel(f"Result: {form} {tense} {name}")
        else:
            wx.MessageBox(result, "Error", wx.OK | wx.ICON_ERROR)

# =======================================================================
# --- Tab 2: Age Calculator ---
# =======================================================================
class AgePanel(wx.Panel):
    
    def __init__(self, par):
        wx.Panel.__init__(self, par)
        main = wx.BoxSizer(wx.VERTICAL)
        
        text = wx.StaticText(self, label="Birth (DD-MM-YYYY):")
        self.pick = wx.TextCtrl(self, size=(150, -1))
        self.pick.SetValue("01-01-2000") 

        button = wx.Button(self, label="Get Age")
        self.Bind(wx.EVT_BUTTON, self.calc, button)
        
        self.res = wx.StaticText(self, label="Result: ")
        
        input = wx.BoxSizer(wx.HORIZONTAL)
        input.Add(text, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 5)
        input.Add(self.pick, 0, wx.ALL, 5)

        main.Add(input, 0, wx.ALL, 5)
        main.Add(button, 0, wx.ALL | wx.EXPAND, 10)
        main.Add(self.res, 0, wx.ALL, 10)
        
        self.SetSizer(main)

    def calc(self, evt):
        
        is_valid, result = _get(self.pick.GetValue())
        
        if is_valid:
            data = result
            now = date.today()
            
            if data > now:
                wx.MessageBox("Birth cannot be future.", "Warning", wx.OK | wx.ICON_WARNING)
                return

          
            num = now.year - data.year - ((now.month, now.day) < (data.month, data.day))
            self.res.SetLabel(f"Result: You are {num} years old.")
        else:
            wx.MessageBox(result, "Error", wx.OK | wx.ICON_ERROR)

# =======================================================================
# --- Tab 3: Countdown to Event ---
# =======================================================================
class CountPanel(wx.Panel):
    """Panel for Countdown calculation."""
    def __init__(self, par):
        wx.Panel.__init__(self, par)
        main = wx.BoxSizer(wx.VERTICAL)
        
        text = wx.StaticText(self, label="Event (DD-MM-YYYY):")
        self.pick = wx.TextCtrl(self, size=(150, -1))
        
        
        now = date.today()
        future = date.fromordinal(now.toordinal() + 30) 
        self.pick.SetValue(future.strftime("%d-%m-%Y"))

        button = wx.Button(self, label="Get Count")
        self.Bind(wx.EVT_BUTTON, self.calc, button)
        
        self.res = wx.StaticText(self, label="Result: ")
        
        input = wx.BoxSizer(wx.HORIZONTAL)
        input.Add(text, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 5)
        input.Add(self.pick, 0, wx.ALL, 5)

        main.Add(input, 0, wx.ALL, 5)
        main.Add(button, 0, wx.ALL | wx.EXPAND, 10)
        main.Add(self.res, 0, wx.ALL, 10)
        
        self.SetSizer(main)

    def calc(self, evt):
        """Performs the Countdown calculation, using if/else for validation."""
        is_valid, result = _get(self.pick.GetValue())
        
        
        if is_valid:
            data = result
            now = date.today()

            if data < now:
                self.res.SetLabel("Result: Event passed!")
                return

           
            diff = data.toordinal() - now.toordinal() 
            self.res.SetLabel(f"Result: {diff} days left.")
        else:
            wx.MessageBox(result, "Error", wx.OK | wx.ICON_ERROR)

# =======================================================================
# --- Main Frame and Application Structure ---
# =======================================================================
class Frame(wx.Frame):
    """The main application window."""
    def __init__(self):
        wx.Frame.__init__(self, None, title="Date Time App", size=(450, 250))
        
        base = wx.Panel(self)
        book = wx.Notebook(base) 
        
        book.AddPage(DayPanel(book), "Day of Week")
        book.AddPage(AgePanel(book), "Age")
        book.AddPage(CountPanel(book), "Countdown")
        
        size = wx.BoxSizer(wx.VERTICAL)
        size.Add(book, 1, wx.EXPAND | wx.ALL, 5)
        base.SetSizer(size)
        
        self.Centre()
        self.Show(True)

class App(wx.App):
    """The wxPython application object."""
    def OnInit(self):
        self.frame = Frame()
        return True

if __name__ == '__main__':
    app = App()
    app.MainLoop()
