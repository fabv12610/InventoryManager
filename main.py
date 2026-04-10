#!/usr/bin/env python

import wx

class HelloFrame(wx.Frame):

    def __init__(self, *args, **kw):
        # ensure the parent's __init__ is called
        super(HelloFrame, self).__init__(*args, **kw)

        # create a panel in the frame
        pnl = wx.Panel(self)

        # put some text with a larger bold font on it
        st = wx.StaticText(pnl, label="Hello, Welcome to Inventory Manager!\nEnter data or import Json to start")
        font = st.GetFont()
        font.PointSize += 10
        font = font.Bold()
        st.SetFont(font)

        # and create a sizer to manage the layout of child widgets
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(st, wx.SizerFlags().Border(wx.TOP|wx.LEFT, 25))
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
        menuBar.Append(helpMenu, "&Help")
        menuBar.Append(modifyMenu, "&Modify")

        # Give the menu bar to the frame
        self.SetMenuBar(menuBar)

        # Finally, associate a handler function with the EVT_MENU event for
        # each of the menu items. That means that when that menu item is
        # activated then the associated handler function will be called.

        #File
        self.Bind(wx.EVT_MENU, self.OnExit,  exitItem)
        self.Bind(wx.EVT_MENU, self.onSave, saveItem)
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
        # Create the dialog with: Parent, Message, Default Dir, Default File, Wildcard, Style
        with wx.FileDialog(self, "Open File", wildcard="TXT files (*.txt)|*.txt",
                           style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST) as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return  # User canceled

    def onSave(self, event):
        pass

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
