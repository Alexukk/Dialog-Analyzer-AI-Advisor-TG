**IMPLEMENTED FUNCTIONALITY** 

1. Telegram chat history parsing algorithm
2. Filtration by date/period
3. Single API request
4. Central configuration file
5. input interface (Console application)
6. Compressed data from the `FullScan` is stored in `/buffer/full_scan_context`

>Application supports analysis of chat's history
> summary saving to the buffer
>Chat summary-based AI advices
> scan may be limited by 1 particular day as well as it can be any range of dates.
> Scenario `DataSearch` provides functionality of an enhanced data value/mention by AI based on Chat history
---

**FUTURE GOALS**

1. Full chat scan & context, main ideas, important highlights buffering for future dialogs // DONE
2. particular data search ex: names, phone numbers, important dates, etc // DONE
3. Dialog topic ideas generation based on chat history. // DONE AS `ContextAdvisor`
4. Communication advices based on chat history. // DONE AS `ContextAdvisor`
5. **Telegram bot interface**
---

**USER GUIDE**

1. Copy the source code from the repository
2. run ```pip install -r requirements.txt```
3. add `.env` file with `OPENROUTER_API_KEY=YOUR_OPENROUTER_API_KEY` line [get your API key here]()
4. Add your chat data [Chat history export guide](./messages/guide.md)
5. run `test.py` _(startup file might differ depending on a version)_