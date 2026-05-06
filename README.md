## MCP Server to connect your LLM with external google spreadsheet

* This MCP Server demonstrates how an simple MCP Server establishes an connection between an personal google spreadsheet and our local LLM based IDE (Claude desktop, Cursor, Google antigravity IDE).
* Here this MCP server is based on expense tracking theme where we can give natural language input to our LLM and it will call our MCP Server to perform these operations 1) Add Expenses 2) List expenses 3) Summarise expenses 4) Delete Expenses without manually entering data.
* We just have to manually create tables and their fields in Google Spreadsheet after that CRUD Operations can be easily done by LLM Itself just giving instructions in normal human language, here it demonstrates how MCP helps to integrate 3rd party services and eliminate manual work, unified context handling and solving tool integration problem.

## How to run it in your IDE

1) Make sure you have atleast one of the AI Supported IDE's installed in your PC such as (Claude desktop, Cursor, Google antigravity IDE), it is important that IDE Supports MCP Protocol so it can act as Host.
2) clone the repository into your P.C, create an venv then activate it, then run this command to install all dependencies:
```bash
pip install -r requirements.txt
```
3) Now create an empty spreadsheet from your google account and create an new table inside same spreadsheet, after creating new table create three fields namely date, type of expense, amount which will help to record the amount, date and category of the expense.
4) Now in order to establish connection between this spreadsheet and our MCP Host (IDE) we need google account service key, now follow these steps to get service account json file which will act as credential to authorize our google account.

    -> Open google cloud console (https://console.cloud.google.com)
    -> Enable the Google Sheets API (click on enable)
    -> Now Navigate to IAM & Admin > Service Accounts, Click Create Service Account at the top and give any name of your service account, after give the role of editor then click on create service account.
    -> To download the json file , In the Service Accounts list, click on the email address of your new service account.
    -> Select the Keys tab at the top, Select JSON as the key type and click Create then.json file (your credentials) will automatically download to your computer.
    
5) Put this .json file in core project directory (inside mcp-servers directory)
6) Create .env file and you have to define variables to define the path of downloaded json and google spreadsheet ID like this:
```bash
GOOGLE_APPLICATION_CREDENTIALS="PATH_OF_DOWNLOADED_SERVICE_ACCOUNT_JSON_FILE"
SPREADSHEET_ID="SPREADSHEET_ID"
```
-> to obtain the spreadsheet id , get it from the url of the spreadsheet, Example URL: https://docs.google.com/spreadsheets/d/1qpyC0XzvTcKT6EISywvqESX3A0MwQoFDE8p-Bll4hps/edit#gid=0, here 1qpyC0XzvTcKT6EISywvqESX3A0MwQoFDE8p-Bll4hps will be your spreadsheet id.

7) Now after these steps your google account is configured successfully, now open the service account credential file and copy the client email from client_email key, now open the spreadsheet, click on share then paste the email and give it editor access then click on done.
8) now go to your IDE's mcp_config.json file in your respective IDE and paste this MCP Client connection code which will help to connect our MCP Server and our MCP Host (IDE).
```bash
{
  "mcpServers": {
    "google-sheets-expense": {
      "command": "c:/Users/Acer/Desktop/mcp-server/venv/Scripts/python.exe",
      "args": [
        "c:/Users/Acer/Desktop/mcp-server/expense_server.py"
      ],
      "env": {
        "GOOGLE_APPLICATION_CREDENTIALS": "PATH_OF_DOWNLOADED_SERVICE_ACCOUNT_JSON_FILE",
        "SPREADSHEET_ID": "SPREADSHEET_ID"
      }
    }
  }
}
```
-> Here in command, paste the runnable python.exe file path of working directory, in "args" paste the absolute path of expense_Server.py file, paste the values of env here in "env".

9) Now after these steps our google spreadsheet is connected successfully and MCP Client is also configured correctly now to test it, give prompt to your AI IDE, Like this "date : 06/05/2026 , category : fuel , expense : 200 inr , add it into spreadsheet", now this command will automatically append those details on that spreadsheet.

10) To run server manually run this command:
```bash
fastmcp run expense_server.py
```
-> to open the server visually via an custom ui to test the parameters manually run this command
```bash
fastmcp dev inspector expense_server.py
```
