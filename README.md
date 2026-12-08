**IMPLEMENTED FUNCTIONALITY** 

1. Telegram chat history parsing algorithm
2. Filtration by date/period
3. divided requests to API to prevent reaching token limits
4. Central configuration file
5. input interface (Console application)
6. data buffering (`./buffer/buffer.txt`)

>yet application supports analysis of chat's history
> with context prompt (runtime input).
> scan may be limited by 1 particular day as well as it can be any range of dates.
---

**FUTURE GOALS**

1. Full chat scan & context, main ideas, important highlights buffering for future dialogs
2. particular data search ex: names, phone numbers, important dates, etc
3. Dialog topic ideas generation based on chat history.
4. Communication advices based on chat history.
5. **Telegram bot interface**
---

**USER GUIDE**

1. Copy the source code from the repository
2. run ```pip install -r requirements.txt```
3. add `.env` file with `GROQ_API_KEY=YOUR_GROQ_API_KEY` line [get your API key here](https://console.groq.com/home)
4. Add your chat data [Chat history export guide](./messages/guide.md)
5. run `test.py` _(startup file might differ depending on a version)_