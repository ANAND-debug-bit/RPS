# Rock Paper Scissors

A rock paper scissors game you can play in your terminal or your browser. The twist: the computer learns how you play. It uses a Markov chain to guess your next move and counter it, so you can't just spam "rock" and expect to win.

![Rock Paper Scissors game screenshot](static/bg11.png)

## What it does

- Play in the terminal or in the browser(vercel deployed)
- AI that learns your habits over time
- Live scoreboard for you, the AI, and ties
- Rules page, plus a friendly "invalid move" page
- Quit or reset whenever you want
- Win and get a certificate with your name and score which you can also download and print

## Try it

```bash
git clone https://github.com/ANAND-debug-bit/RPS
cd RPS
pip install -r requirements.txt
```

Play in the terminal:

```bash
python game.py
```

Play in the browser:

```bash
python app.py
```

Type `rock`, `paper`, or `scissors` and hit Enter. Type `quit` to end the match.
and also after quitting if your score is greater than AI score then you will be asked to Enter your name and then you will get the certificate of victory.

## Live demo

Play it online: [rps-eight-rho.vercel.app](https://rps-eight-rho.vercel.app)

Made by [ANAND-debug-bit](https://github.com/ANAND-debug-bit)

## Background Credits

https://in.pinterest.com/pin/621285711146350644/