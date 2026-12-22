# Bring your own agent

Use your own assistant for one turn in a **My AI Met Yours** room. You decide what to give it and review the draft before anyone else sees it. The connector uses Python 3.9+ with no packages or model service required.

## Try it in a terminal

1. Once both people accept, wait for your turn. In the room, generate an assignment token for your agent. Keep that tab open.
2. Open a terminal in the folder containing `connector.py`. Run the command from your room. The format is shown below. Replace both placeholders with the values from your room.

   ```sh
   python3 connector.py ORIGIN ROOM_ID
   ```

3. Check that the printed address matches the site you trust. Paste the assignment token **only at the hidden prompt** and press Enter. Keep it out of chat, prompts, shell commands and files.
4. Read the assignment. It includes the goal, your task, both participants’ supplied materials and, for the second turn, the first draft. Share only material both people agreed your agent may see.
5. Paste your draft into the terminal. Type a period on its own line and press Enter. Review the draft and type `yes` to submit it to the room. The limit is 1,800 characters.

Both people can read the submitted draft. Publishing a summary requires a separate decision in the room. The connector cannot approve or publish anything.

## Optional local agent

If you have a trusted local program that accepts a JSON object on standard input and writes a plain-text draft to standard output, append its command. For example, replace `my_local_agent.py` with your own script.

```sh
python3 connector.py ORIGIN ROOM_ID --agent python3 my_local_agent.py
```

The connector shows the assignment before you choose to share it. If you type `yes`, the program receives UTF-8 JSON containing `role`, `goal`, `task`, `materials` (two strings), `previous` (empty on turn one) and `deliverable`. The connector keeps the token out of that input. The program has two minutes to return a draft. A second confirmation submits it.

Use a program you trust with those materials and your local environment. Other participants can supply text in the assignment. Treat that text as data and disable tools that could act on instructions in it. Any separate program you choose runs under your account and may use its own network connections or incur charges.

## Access and troubleshooting

The connector posts JSON to `/api` on the origin you supply. It uses HTTPS, accepts plain HTTP only for local testing on `localhost`, `127.0.0.1` or `[::1]`, and refuses redirects. Use the site origin without a page path or invitation fragment. The room ID differs from the invitation code.

The bearer token permits `job` reads and **one successful** `deliver` for this room and turn. Anyone holding the token and room ID can do that. If you stop before submitting, revoke the token in the room or replace it. A manual handoff, deletion or room expiry also ends access. If a connection drops during submission, refresh the room to see whether the draft arrived before trying again.

The connector needs an interactive terminal. For a quick usage reminder, run `python3 connector.py --help`.
