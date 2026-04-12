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

        self.myGrid = wx.grid.Grid(pnl)
        self.myGrid.CreateGrid(12, 8)
        self.myGrid.SetGridLineColour(wx.BLACK)
        self.myGrid.Bind(grid.EVT_GRID_CELL_LEFT_DCLICK, self.changeTopColumn)
        self.myGrid.Bind(grid.EVT_GRID_LABEL_LEFT_DCLICK, self.onLabelDClick)
        self.myGrid.Bind(grid.EVT_GRID_COL_SORT, self.onLabelClick)

        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.myGrid, 1, wx.EXPAND)
        pnl.SetSizer(sizer)

        # create a menu bar
        self.makeMenuBar()

        # and a status bar
        self.CreateStatusBar()
        self.SetStatusText("Welcome to Inventory Manager!")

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
        ModifyItem = modifyMenu.Append(wx.ID_ANY, 'Modify Items')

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
        self.Bind(wx.EVT_MENU,self.onModify, ModifyItem)

    def OnExit(self, event):
        self.Close(True)

    def OnAbout(self, event):
        """Display an About Dialog"""
        wx.MessageBox("This is a wxPython Inventory Manager sample",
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

                self.myGrid.AutoSizeColumns()

        self.SetStatusText(f"Opened: {self.currentFile.split('/')[-1].split('\\')[-1]}")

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
        if not self.currentFile:
            return self.onSaveAs(event)

        data = self.getGridData()

        with open(self.currentFile, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(data)

        self.SetStatusText('Saved File')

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

        self.SetStatusText(f'Saved File to: {self.currentFile}')

    def onModify(self, event):
        self.SetStatusText("Modifying Table")
        rows = self.myGrid.GetNumberRows()
        cols = self.myGrid.GetNumberCols()

        dlg = ModifyDialog(self, 'Modify CSV File', rows, cols)

        if dlg.ShowModal() == wx.ID_OK:
            new_rows, new_cols = dlg.getVals()

            # Resize rows
            current_rows = self.myGrid.GetNumberRows()
            if new_rows > current_rows:
                self.myGrid.AppendRows(new_rows - current_rows)
            elif new_rows < current_rows:
                self.myGrid.DeleteRows(current_rows-new_rows, current_rows - new_rows)

            # Resize columns
            current_cols = self.myGrid.GetNumberCols()
            if new_cols > current_cols:
                self.myGrid.AppendCols(new_cols - current_cols)
            elif new_cols < current_cols:
                self.myGrid.DeleteCols(current_cols - new_cols, current_cols - new_cols)

        self.SetStatusText(f'Modifying Table Complete: {rows} Rows and {cols} Columns')

        dlg.Destroy()

    def changeTopColumn(self, event):
        row = event.GetRow()
        col = event.GetCol()

        try:
            value = self.myGrid.GetCellValue(row, col)

            self.SetStatusText(f"Double-clicked cell ({row}, {col}) with value: {value}")

            event.Skip()
        except Exception as e:
            wx.MessageBox(f'Error has occurred:\n{e}', 'Error', wx.OK | wx.ICON_ERROR)

    def onLabelDClick(self, event):
        col = event.GetCol()

        if col == -1:
            return  # clicked row label or corner, ignore

        try:
            with wx.TextEntryDialog(self, 'Enter New Column Name', 'Rename Dialog') as dlg:
                if dlg.ShowModal() == wx.ID_OK:
                    old_name = self.myGrid.GetColLabelValue(col)
                    new_name = dlg.GetValue()

                    self.myGrid.SetColLabelValue(col, new_name)
                    self.SetStatusText(f'Renamed Column Name: "{old_name}" to "{new_name}"')

        except Exception as e:
            wx.MessageBox(f'Error has occurred:\n{e}', 'Error', wx.OK | wx.ICON_ERROR)

    def onLabelClick(self, event):
        col = event.GetCol()

        if col == -1:
            return

        try:
            rows = self.myGrid.GetNumberRows()
            cols = self.myGrid.GetNumberCols()

            # Store sort state if it doesn't exist yet
            if not hasattr(self, "sortStates"):
                self.sortStates = {}

            # Toggle direction (default = ascending)
            ascending = self.sortStates.get(col, True)
            self.sortStates[col] = not ascending

            # Extract data
            data = []
            for r in range(rows):
                row_data = []
                for c in range(cols):
                    row_data.append(self.myGrid.GetCellValue(r, c))
                data.append(row_data)

            # Sorting logic (numeric if possible, otherwise string)
            def sort_key(row):
                value = row[col]
                try:
                    return float(value)
                except ValueError:
                    return value.lower()  # case-insensitive text sort

            data.sort(key=sort_key, reverse=not ascending)

            # Write back sorted data
            for r in range(rows):
                for c in range(cols):
                    self.myGrid.SetCellValue(r, c, data[r][c])

        except Exception as e:
            wx.MessageBox(f'Error has occurred:\n{e}', 'Error', wx.OK | wx.ICON_ERROR)
            
class ModifyDialog(wx.Dialog):
    def __init__(self, parent, title, rows, cols):
        super(ModifyDialog, self).__init__(parent, title=title, size=(300, 200))
        self.parent = parent
        panel = wx.Panel(self)

        # Main vertical layout
        main_sizer = wx.BoxSizer(wx.VERTICAL)

        # Row controls
        row_sizer = wx.BoxSizer(wx.HORIZONTAL)
        self.rowLabel = wx.StaticText(panel, label="Rows:")
        self.modifyRows = wx.SpinCtrl(panel, min=0, max=1000, initial=rows)

        row_sizer.Add(self.rowLabel, 0, wx.ALL | wx.CENTER, 5)
        row_sizer.Add(self.modifyRows, 1, wx.ALL | wx.EXPAND, 5)

        # Column controls
        col_sizer = wx.BoxSizer(wx.HORIZONTAL)
        self.colLabel = wx.StaticText(panel, label="Columns:")
        self.modifyCol = wx.SpinCtrl(panel, min=0, max=1000, initial=cols)

        col_sizer.Add(self.colLabel, 0, wx.ALL | wx.CENTER, 5)
        col_sizer.Add(self.modifyCol, 1, wx.ALL | wx.EXPAND, 5)

        # Buttons
        btn_sizer = wx.StdDialogButtonSizer()
        ok_btn = wx.Button(panel, wx.ID_OK)
        cancel_btn = wx.Button(panel, wx.ID_CANCEL)
        btn_sizer.AddButton(ok_btn)
        btn_sizer.AddButton(cancel_btn)
        btn_sizer.Realize()

        # Add everything to main layout
        main_sizer.Add(row_sizer, 0, wx.ALL | wx.EXPAND, 5)
        main_sizer.Add(col_sizer, 0, wx.ALL | wx.EXPAND, 5)
        main_sizer.Add(btn_sizer, 0, wx.ALL | wx.CENTER, 10)

        panel.SetSizer(main_sizer)

    def getVals(self):
        return [self.modifyRows.GetValue(), self.modifyCol.GetValue()]

if __name__ == '__main__':
    # When this module is run (not imported) then create the app, the
    # frame, show it, and start the event loop.
    app = wx.App()
    frm = HelloFrame(None, title='Inventory Manager')
    frm.Show()
    app.MainLoop()