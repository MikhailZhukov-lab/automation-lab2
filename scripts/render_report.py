from pathlib import Path
import win32com.client
root=Path(__file__).resolve().parents[1]
source=root/'Лабораторна_8_Жуков_Михайло_Варіант_1.docx'
word=win32com.client.DispatchEx('Word.Application')
word.Visible=False; word.DisplayAlerts=0
try:
    document=word.Documents.Open(str(source),ReadOnly=True)
    document.Repaginate()
    document.ExportAsFixedFormat(str(source.with_suffix('.pdf')),17)
    print('Pages:',document.ComputeStatistics(2))
    document.Close(False)
finally: word.Quit()
