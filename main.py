#!/usr/bin/env python
import wx
import csv
from wx import grid

class HelloFrame(wx.Frame):

    def __init__(self, *args, **kw):
        # ensure the parent's __init__ is called
        super(HelloFrame, self).__init__(*args, **kw)

        # create a panel in the frame
        self.currentFile = None
        pnl = wx.Panel(self)


        #Added a box to show user instructions
#        wx.MessageBox("Hello, Welcome to Inventory Manager!\nEnter data or import CSV to start",
#                      "Inventory Manager",wx.OK|wx.ICON_INFORMATION)

        self.myGrid = wx.grid.Grid(pnl)
        self.myGrid.CreateGrid(12, 8)
        self.myGrid.SetGridLineColour(wx.BLACK)

        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.myGrid, 1, wx.EXPAND)
        pnl.SetSizer(sizer)

        # create a menu bar
        self.makeMenuBar()

        # and a status bar
        self.CreateStatusBar()
        self.SetStatusText("Welcome to wxPython!")


    def makeMenuBar(self):
        """
        A menu bar is composed of menus, which are composed of menu items.
        This method builds a set of menus and binds handlers to be called
        when the menu item is selected.
        """

        # Make a file menu with Hello and Exit items
        fileMenu = wx.Menu()
        # When using a stock ID we don't need to specify the menu item's
        # label
        exitItem = fileMenu.Append(wx.ID_EXIT)
        saveItem = fileMenu.Append(wx.ID_SAVE)
        saveAsItem = fileMenu.Append(wx.ID_SAVEAS)
        loadItem = fileMenu.Append(wx.ID_OPEN, 'Load File')
        # Now a help menu for the about item
        helpMenu = wx.Menu()
        aboutItem = helpMenu.Append(wx.ID_ABOUT)

        #make modify menu for modifying traits
        modifyMenu = wx.Menu()
        AddItem = modifyMenu.Append(wx.ID_ANY, 'Add Items')
        RemoveItem = modifyMenu.Append(wx.ID_ANY, 'Remove Items')

        # Make the menu bar and add the two menus to it. The '&' defines
        # that the next letter is the "mnemonic" for the menu item. On the
        # platforms that support it those letters are underlined and can be
        # triggered from the keyboard.
        menuBar = wx.MenuBar()
        menuBar.Append(fileMenu, "&File")
        menuBar.Append(modifyMenu, "&Modify")
        menuBar.Append(helpMenu, "&Help")

        # Give the menu bar to the frame
        self.SetMenuBar(menuBar)

        # Finally, associate a handler function with the EVT_MENU event for
        # each of the menu items. That means that when that menu item is
        # activated then the associated handler function will be called.

        #File
        self.Bind(wx.EVT_MENU, self.OnExit,  exitItem)
        self.Bind(wx.EVT_MENU, self.onSave, saveItem)
        self.Bind(wx.EVT_MENU, self.onSaveAs, saveAsItem)
        self.Bind(wx.EVT_MENU, self.onOpen, loadItem)

        #About
        self.Bind(wx.EVT_MENU, self.OnAbout, aboutItem)

        #Modify
        #modification needed in the future
        self.Bind(wx.EVT_MENU,self.onAdd, AddItem)
        self.Bind(wx.EVT_MENU,self.onRemove, RemoveItem)


    def OnExit(self, event):
        """Close the frame, terminating the application."""
        self.Close(True)

    def OnAbout(self, event):
        """Display an About Dialog"""
        wx.MessageBox("This is a wxPython Hello World sample",
                      "Inventory Manager",
                      wx.OK|wx.ICON_INFORMATION)

    def onOpen(self, event):
        with wx.FileDialog(self, "Open CSV File",
                           wildcard="CSV files (*.csv)|*.csv",
                           style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST) as fileDialog:

            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return

            self.currentFile = fileDialog.GetPath()

            with open(fileDialog.GetPath(), 'r', encoding='utf-8') as file:
                data = list(csv.reader(file, delimiter=','))

                if not data:
                    return  # empty file, nothing to load

                # Separate header and body
                # Separate header and body
                header = data[0]
                body = data[1:]

                rows = len(body)
                cols = len(header)

                # Resize rows
                current_rows = self.myGrid.GetNumberRows()
                if rows > current_rows:
                    self.myGrid.AppendRows(rows - current_rows)
                elif rows < current_rows:
                    self.myGrid.DeleteRows(0, current_rows - rows)

                # Resize columns
                current_cols = self.myGrid.GetNumberCols()
                if cols > current_cols:
                    self.myGrid.AppendCols(cols - current_cols)
                elif cols < current_cols:
                    self.myGrid.DeleteCols(0, current_cols - cols)

                # Set column labels (skip first column)
                for c, label in enumerate(header):
                    self.myGrid.SetColLabelValue(c, label)

                # Fill data
                for r, row in enumerate(body):
                    for c, value in enumerate(row):
                        self.myGrid.SetCellValue(r, c, value)

    def getGridData(self):
        rows = self.myGrid.GetNumberRows()
        cols = self.myGrid.GetNumberCols()

        header = [self.myGrid.GetColLabelValue(c) for c in range(cols)]
        data = [header]

        for r in range(rows):
            row_data = []
            for c in range(cols):
                row_data.append(self.myGrid.GetCellValue(r, c))
            data.append(row_data)

        return data

    def onSave(self, event):
        if not hasattr(self, "currentFile"):
            return self.onSaveAs(event)

        data = self.getGridData()

        with open(self.currentFile, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(data)

    def onSaveAs(self, event):
        with wx.FileDialog(self, "Save CSV File",
                           wildcard="CSV files (*.csv)|*.csv",
                           style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT) as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return

            path = fileDialog.GetPath()
            data = self.getGridData()

            with open(path, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(data)

            self.currentFile = path

    def onAdd(self, event):
        pass

    def onRemove(self, event):
        pass


if __name__ == '__main__':
    # When this module is run (not imported) then create the app, the
    # frame, show it, and start the event loop.
    app = wx.App()
    frm = HelloFrame(None, title='Inventory Manager')
    frm.Show()
    app.MainLoop()
