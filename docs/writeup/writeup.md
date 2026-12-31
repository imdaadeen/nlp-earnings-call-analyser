# Gloomier than usual: negative tone in earnings calls and what followed for US mega cap stocks

*31 December 2026. US mega caps, 53 companies. Results include calls held up to September 2026, from a run on 30 December.*

## Summary

When management answers analysts’ questions more negatively than it usually does, the shares tend to do slightly worse over the next two days than the earnings and revenue numbers would explain. In the main test, 2,660 calls by 46 US mega caps (companies worth at least $200bn), the difference is about a third of a percentage point for a call one standard deviation gloomier than normal (−0.34, 95% range −0.59 to −0.10). A later, exploratory estimate covers all 53 mega caps in the S&P 500 that hold quarterly calls, with calls up to September 2026. It is a little smaller, at −0.28, and its range just includes 0 (−0.57 to +0.01).

That is too small to trade on by itself. Its use is as a prompt to go back to the transcript, because the same score can mean very different things. In 2025 JPMorgan’s jumped because its executives were talking about a recession. Palantir’s jumped because its executives kept saying they solve customers’ problems. At Texas Instruments the score improved on a call where four analysts asked why management sounded more cautious, and the shares fell 14.5% against the market in two days.

**Headline (exploratory).** One standard deviation more negative wording went with a return of **−0.28 (−0.57 to +0.01)** points on the call day and the next day, using 3,320 calls by 53 companies. The original test on 46 companies gave −0.34 (−0.59 to −0.10). The combined number cannot show whether the calls held January to September 2026 agree with earlier ones, because they are only about 5% of the calls.

What an analyst can take from the work so far:

- **Tone at the call carries some information beyond the surprise.** The link is modest, and it is an association. Daily prices cannot separate the Q&A from the release that came hours before it.
- **There is no evidence that it predicts what comes later.** Results for the next three months’ returns, for volatility and for next quarter’s earnings surprise are all inconclusive.
- **The weak returns sit in the most negative fifth of calls.** They lagged SPY by 0.42% on average, but 46% of them still did not fall, and an ordinary amount of gloom carried no information.
- **Company context decides what a flag is worth.** Of the ten companies with the most unusual tone in 2025, five had scores distorted by vocabulary that had little to do with trading conditions. In 2026 it was two of the ten, Amgen and Palantir.
- **Ranking stocks on tone alone did not work in the 2025 example.** The five most negative and five least negative companies had almost the same returns afterwards. The 2026 list was no clearer. The least negative five did about one point better over two days, but tone and return were not related across the 30 calls.

**What comes next.** This first report covers the word count, an update is coming soon. It will use a large language model to look at the context behind the negative words, including what they refer to, and how management responds when challenged.

## 1. Why listen for a change

Results are usually out before the earnings call starts. The prepared remarks are scripted, whereas the Q&A is where analysts press on what the release left out, and where management has the least control over the words it uses. Research supports paying attention to it, Matsumoto, Pronk and Roelofsen (2011) find that calls add information beyond the press release and that the discussion with analysts is the more informative part.

However, the levels of tone are hard to compare. A bank discusses losses and delinquencies every quarter, a cybersecurity company discusses threats, and some executives are gloomier by temperament. Davis et al. (2015) highlight this as manager-specific optimism in call tone. This project therefore compares each company with itself. It takes the share of negative words in management’s answers and subtracts the average of the same company’s previous four calls. The difference is called **unexpected negativity**. A positive number means the Q&A was more negative than that company’s recent habit.

The closest earlier study is Druz et al. (2020). Across roughly 100,000 US calls from 2003 to 2016, they find that a one standard deviation rise in the negativity of answers goes with a two day abnormal return 0.32 points lower. The estimate here for the largest companies is close to that, although the two studies measure tone and control for results differently. Earlier work also reports drift: Price et al. (2012) find that call tone outweighs the earnings surprise over the following 60 trading days, while Druz et al. find no such drift after gloomier answers. Whether either pattern survives among the most closely followed shares in the world was an open question when work on this project began.

## 2. What the numbers say

### The two day reaction

**Table 1. Return on the call day and the next day, for one standard deviation more negative wording (points, 95% range)**

|  | 53 companies | Original 46 |
| --- | --- | --- |
| Finished study, calls held January 2007 to December 2025 | −0.31 (−0.54 to −0.08) | −0.34 (−0.59 to −0.10) |
| **Combined, calls held November 2006 to September 2026** | **−0.28 (−0.57 to +0.01)** | **−0.34 (−0.56 to −0.13)** |

*Returns are measured against SPY and hold constant the EPS surprise, the revenue surprise, the return over the 59 trading days before the call, the usual level of negativity and the length of the Q&A. The combined result uses repaired transcripts; see Appendix B. One standard deviation is 0.2112 percentage points, about one extra negative word in every 470. Both rows cover the same companies: the second row adds calls, not companies.*

The 46 company column of the first row is the confirmatory result. Its hypotheses, model and sample rule were established prior to price or earnings data being downloaded, and those 46 companies played no part in developing the method. It stays significant after allowing for the fact that four outcomes were tested (adjusted p 0.022). Everything else in this report is exploratory.

Past results were known when the combined analysis, the repairs and the 53 companies were chosen. The combined analysis was fixed prior to the 2026 result being calculated.

The two columns of the combined row differ. For the original 46 companies the estimate is unchanged. The 53 company range is also calculated more cautiously, by a rule set in advance. With the study’s usual method it would be −0.51 to −0.06 (Appendix B).

### How big is it?

Small. The two day abnormal return on these calls has a standard deviation of 6.46%, so the estimate is about 5% of a normal move. The full model, including company effects, explains about 4% of the variation in returns. No analyst could see this in a single call.

Sorting the calls into fifths gives a more practical picture.

![Figure 1. Average two-day return by fifth of unexpected negativity](figures/fig1_fifths.png)

*Figure 1. 3,162 calls held 9 November 2006 to 17 December 2025, 53 companies, repaired transcripts. Simple averages with no controls and no significance test. New descriptive analysis, added for this report.*

The most negative fifth lagged SPY by 0.42% on average, and 53.6% of those calls were followed by a relative fall. The other four fifths gained between 0.31% and 0.51%, with falls in 48% to 50% of cases. Among the original 46 companies the slope is more even: +0.53%, +0.51%, +0.09%, +0.07% and −0.52% from least to most negative. In both samples the clearest weakness is at the gloomy end. Druz et al. (2020) report the same asymmetry, with rises in negativity mattering more than falls.

A 53.6% hit rate is a reason to read a transcript. It is a poor reason to change a rating.

### What happens after the first two days

**Table 2. Later outcomes, for one standard deviation more negative wording (95% range). Calls held January 2007 to December 2025**

| Outcome | Prediction | 53 companies | Original 46 | Reading |
| --- | --- | --- | --- | --- |
| Return against SPY, days 2 to 60 (points) | Lower | +0.39 (−0.01 to +0.78) | +0.37 (−0.15 to +0.90) | Inconclusive |
| Change in volatility (%) | Higher | −0.4 (−1.5 to +0.7) | −0.7 (−1.8 to +0.5) | Inconclusive |
| Next quarter’s EPS surprise (basis points of price) | Lower | −0.8 (−2.9 to +1.2) | −0.3 (−2.7 to +2.1) | Inconclusive |

None of these supports the prediction. The drift estimate even has the wrong sign: shares did slightly better over the next three months after gloomier calls, though the range includes 0. That is no evidence of slow pricing, which is what a trading strategy would need. The volatility and earnings tests also came back inconclusive, and the earnings test had only about a third of its planned sensitivity. Adding calls up to September 2026 does not change this for any of the three outcomes or for either group of companies.

### How far to trust the two day result

The sign is steady. All 17 planned checks give a negative estimate (−0.22 to −0.39), and removing any one of the 46 companies leaves it negative. The strength is less secure:

- The study does not count the word “question” as negative, because on a call it nearly always refers to an analyst’s question. Counting it cuts the estimate to −0.22, and the range then includes zero (−0.52 to +0.07).
- Leaving out Bank of America, Cisco or Palantir pushes two of the three significance measures just above 5%.
- Company by company, the estimates split evenly: 21 negative and 21 positive. Only Cisco and RTX are clearly different from zero, against about two expected by chance.

So the result describes the group on average. It should not be used to claim that tone “works” for one stock and fails for another.

## 3. What the word count can and cannot see

Three different things are easily run together under the word “sentiment”. This report keeps them apart.

**Table 3. Three ways of reading a call**

|  | Word count | Contextual language model | Analyst judgement |
| --- | --- | --- | --- |
| Question it answers | Is management using more negative words than usual? | What is the sentence about, and is it bad for the company? | Does it change the view on the stock? |
| Strength | Transparent, repeatable, tested here on thousands of calls | Can tell a customer’s problem from the company’s own | Knows the company, the cycle and what was expected |
| Weakness | Blind to meaning | Needs checking against human readers; can be confidently wrong | Slow, and coloured by hindsight |
| Status in this project | Main measure, tested | In progress; covered in the next update | Illustrated in sections 4 and 5 by one model assisted reading. |

The dictionary is Loughran and McDonald’s (2011), built for financial text because general word lists treat “tax”, “cost” and “liability” as bad news, which remains the core of this study. Huang, Wang and Yang (2023) show that a finance trained language model, FinBERT, labels the sentiment of analyst report sentences more accurately. That makes contextual models a sensible second layer. It does not make their output a fact, and this project’s work on one is still under way (section 7). The gap matters because a call dominated by currency losses and one dominated by falling demand can receive the same score, although only the second may change the view of the business.

To see what drives a score, each one can be split into the words behind it. Figure 2 does this for four calls from 2025.

![Figure 2. Words that moved the score on four calls](figures/fig2_words.png)

*Figure 2. Contributions sum exactly to each call’s unexpected negativity. Orange bars are words used less than usual. Source: study transcripts and dictionary; full list in the supporting file [`word_contributions_2025.csv`](data/word_contributions_2025.csv).*

- **Palantir.** “Problem” was used 9 times, against once in the previous four calls together. It accounts for the whole increase. In context: “It’s did we solve the problem.”
- **Gilead.** 9 of the 13 negative words were “prevention”, as in HIV prevention. The dictionary marks the name of a growing market as bad news.
- **Texas Instruments.** “Decline” appeared 24 times across the previous four calls and not once on this one. The recovery had removed the word. The caution that replaced it used words the negative list does not contain.
- **JPMorgan.** Recession, volatility and unemployment all appear, and they mean what they say. Even here some of the 10 uses of “bad” are about “bad expenses” and “bad volatility”.

## 4. From a flag to a reason

These four calls show the range of what a tone flag can mean. They are illustrations, chosen from the ten 2025 companies in section 5 after finding their results, so they are not evidence that a flag works. The comments on guidance, confidence and other themes here and in section 5 come from a reading of each Q&A, supported by quotation. For 3 of the 4 calls, analysts’ average forecasts from just before the call are compared with those about a month later. Results came out alongside the calls, so a change in forecasts cannot be credited to tone.

### Texas Instruments, second quarter 2025: the caution the score missed

**Unexpected negativity: −1.29 standard deviations. Two day return against SPY: −14.5%.**

On paper this was TI’s least negative call of 2025. Revenue and EPS both beat consensus, and 4 of 5 end markets were recovering. Yet the first question, from Stacy Rasgon, was about management’s tone. Ross Seymore, Vivek Arya and William Stein came back to it. Arya put it sharply: “You quantified it; it wasn’t just tone.”

By Arya’s account, the chief executive had spoken in late May of growth accelerating through the year. The Q3 guide implied a slowdown to about 11%, from about 16%. Management’s explanation was that customers had probably bought ahead of tariffs:

> “I do believe it ran a little hot. This is where I want it to be a little bit more cautious into Q3.” (Haviv Ilan, chief executive)

The debate on TI was how much of the recovery was real demand. This answer moved some of the second quarter’s strength from “cycle” to “pull-ins”, which bears directly on the following quarters’ estimates. CapEx guidance was unchanged at $5bn for 2025 and $2bn to $5bn for 2026.

Analysts’ forecasts did not follow the shares down. A month later, average revenue forecasts for 2025 and 2026 were each up by between 1% and 2%, helped by a second quarter that beat expectations, while EPS forecasts had moved by less than 1%. Why would higher sales bring no extra EPS? Thinner margins are one possible answer and tax or other costs are another, since the company’s July guidance left out the new US tax law. These figures cannot say which, so it is a question to check, starting with gross margin in Table 7.

The negative count fell because “decline” vanished. Two simpler signals pointed the other way. The dictionary’s separate list of uncertainty words rose to 1.03% of management’s words, from an average of 0.67%, and four analysts independently challenged the change in message. Both can be measured across every call, and neither has been tested here.

### JPMorgan, first quarter 2025: a macro warning from a company in good shape

**Unexpected negativity: +3.10 standard deviations, the largest of the 40 calls examined. Two day return against SPY: +0.6%.**

The call took place 9 days after the April 2025 tariff announcements. Asked about credit, Jamie Dimon relayed the bank’s own economists: “They think it’s about 50/50 for a recession.” The prepared remarks backed up the words. The bank gave the downside scenarios more weight, lifted the average unemployment rate in its loan loss reserve to 5.8% from 5.5%, and took “a cautious stance on the investment banking outlook”.

The bank’s own numbers did not deteriorate. The reserve build was, in management’s words, not driven “to any meaningful degree” by actual credit performance. Guidance for net interest income excluding Markets stayed at about $90bn, and for card charge offs at about 3.6%. Guidance for total net interest income rose to about $94.5bn from $94bn, but management expected most of the increase to be offset in other income. Asked whether clients were drawing down credit lines, Jeremy Barnum said: “no, at least not yet”.

The gloom was about the economy. For a JPMorgan model it argued for scenario work on reserves and investment banking fees, and gave little reason to cut the base case. Analysts’ forecasts fit that reading: a month later, the averages for 2025 and 2026 revenue and EPS had each moved by less than 1%. It may have had more to say about lenders with weaker borrowers. The shares ignored it over 2 days and beat SPY by 5.9% over the following 59 trading days.

### Palantir, third quarter 2025: vocabulary, and a warning about it

**Unexpected negativity: +1.60 standard deviations. Two day return against SPY: −8.6%.**

Management raised full year revenue guidance to between $4.396bn and $4.400bn after 63% growth, and spoke with more swagger than caution. The words that raised the score were “problem” (customers’ problems), “controversial” (its defence and immigration work) and “adversaries” (America’s).

The shares then fell 8.6% against the market in 2 days and a further 24.4% over the next 59 trading days. Forecasts went the other way. The company had raised its 2025 revenue guidance by about 6%, and a month after the call analysts’ average forecasts for 2026 were about 11% higher for revenue and 18% higher for EPS. A backtest would record this as a success for the signal, and that would be a mistake. Nothing negative was said about the business in the words that triggered the flag, and there is no evidence that they were why the shares fell. A tone screen that nobody reads will collect coincidences like this and count them as skill. Palantir is also 1 of the 3 companies whose removal weakens the main result.

### American Express, first quarter 2025: worried questions, steady answers

**Unexpected negativity: +1.29 standard deviations. Two day return against SPY: −1.9%.**

“Unemployment” came up 9 times in management’s answers and “delinquency” 8 times, largely because analysts kept returning to credit. The answers were firm: spending in early April was in line with Q1, delinquency among newer customers was about 30% lower than for the same group in 2019, and guidance held at 8% to 10% revenue growth and EPS of $15.00 to $15.50. That guidance already assumed a peak unemployment rate of about 5.7% in the reserve calculation. Stephen Squeri also ruled out a retreat on investment:

> “I’m not going to pass up good opportunities to invest for the future just to hit a number.”

A word count of the answers partly measures the questions. The useful observation is that management named its key risk, white collar unemployment, quantified the assumption, and kept its spending plans. An analyst could monitor each of those next quarter. The shares beat SPY by 6.3% over the next 59 trading days.

## 5. Ten companies with the most unusual tone

### The 2026 list

The ranking averages each company’s unexpected negativity over its calls held January to September 2026. The five highest and five lowest are listed with no substitutions, and the call examined is each company’s most extreme one in the direction that put it on the list.

The second group is called “least negative” because the score counts negative words only. It is also measured against each company’s own past. JPMorgan and Palantir were the two most negative companies in 2025, so part of their low score in 2026 is a return to normal.

Table 4. Tone and share price, calls held January to September 2026

| Company | Average unexpected negativity, 2026 (SD) | Call examined | That call (SD) | Two-day return vs SPY | Days 2 to 60 vs SPY | What moved the score |
| --- | --- | --- | --- | --- | --- | --- |
| Most negative |  |  |  |  |  |  |
| Philip Morris | +1.29 | Q1 2026, 22 April | +2.13 | +9.6% | +9.9% | Flavour bans, past currency losses, figures of speech |
| Mastercard | +0.94 | Q1 2026, 30 April | +1.80 | −7.0% | +10.3% | Middle East conflict |
| Exxon Mobil | +0.85 | Q1 2026, 1 May | +1.42 | −0.3% | +1.6% | Strait of Hormuz, damaged plants in Qatar |
| Amgen | +0.73 | Q4 2025, 3 February | +2.78 | +10.3% | −16.1% | Mostly medical vocabulary |
| Johnson & Johnson | +0.60 | Q4 2025, 21 January | +1.09 | −1.5% | +4.2% | Talc litigation, clinical vocabulary |
| Least negative |  |  |  |  |  |  |
| Eli Lilly | −1.62 | Q2 2026, 5 August | −1.86 | +7.1% | +15.0% | Trial vocabulary from 2025 dropped out |
| JPMorgan | −0.94 | Q4 2025, 13 January | −1.73 | −4.5% | +2.9% | “Recession” and “unemployment” dropped out |
| Thermo Fisher Scientific | −0.67 | Q2 2026, 23 July | −1.06 | +9.1% | +16.6% | Fewer negative words, demand picking up |
| Palantir | −0.60 | Q1 2026, 4 May | −0.93 | −10.7% | −7.1% | Vocabulary, several words about competitors |
| Apple | −0.48 | FQ3 2026, 30 July | −1.08 | −11.3% | +11.7% | Only 1 negative word |

SD = standard deviations of 0.2112 points. Days 2 to 60 are trading days. Amgen’s place rests on one call; its April call was less negative than usual. 7 of the 10 examined calls followed a beat on both EPS and revenue consensus. JPMorgan missed both, with EPS reduced by the Apple Card reserve. Exxon Mobil missed slightly on revenue and Johnson & Johnson’s EPS was in line.

Tone and return were not related across these calls. Over the 15 calls on each side, the five most negative companies averaged +0.3% against SPY over two days and the five least negative +1.3%. Over days 2 to 60 the averages were +3.8% and +4.5%. Both gaps run in the direction of the main result, but across the 30 calls the correlation between tone and the two day return was +0.07. The two highest scores in the table, Amgen and Philip Morris, came with rises of about 10%. 30 calls are too few to test anything. Appendix F shows all of them.

![Figure 3. Tone and two day return, 30 calls held January to September 2026](figures/fig3_thirty_calls_2026.png)

*Figure 3. All 30 usable calls of the ten companies, January to September 2026.*

### Four case studies

The two highest and two lowest companies on the list each get a closer look. In every case the results came out just before the call, so the share price reaction cannot be credited to tone.

#### Philip Morris, 22 April 2026: U.S. ZYN growth depends on products it cannot sell yet

**Result.** Adjusted diluted EPS was $1.96, above the company’s own forecast of $1.80 to $1.85, and both EPS and revenue beat consensus. Organic net revenue grew 2.7%, where management had expected it to be broadly flat. IQOS and pricing made the difference. US ZYN shipments fell 23.5% as distributors ran down stock, while the volume bought by consumers rose about 10%.

**What moved the score.** “Disruption” and “difficult” (4 uses each) and “lose” and “losses” (3 each) added the most. “Disruption” was about flavour bans in Poland and Hungary, Ukraine and Japan’s tax rise. All three uses of “lose” were figures of speech, such as “lose track”, and “losses” were currency losses in 2025. The words that carried news were “problem” and “limitation”.

**What management said.** Gerald Pascarelli (Needham) asked whether the move to stronger pouches would help ZYN Ultra. The CFO named the gap directly: ZYN has nothing above 6 milligrams in the U.S. and few flavours.

**Guidance.** Organic growth guidance for 2026 was held at 5% to 7% for net revenue and 7% to 9% for operating income. Adjusted diluted EPS moved from $8.38 to $8.53 in February to $8.36 to $8.51, a change due to currency alone.

**The debate.** Is US ZYN losing ground to stronger and fruitier pouches, or only waiting for approval of ZYN Ultra? The CFO put consumer volume growth at 5% to 6% in the latest week, against 10% for the quarter. The forecast line to check is US smoke-free revenue in the second half.

**What followed.** The shares beat SPY by 9.6% over two days and by a further 9.9% over days 2 to 60. The most negative company on the list had one of its best reactions, the opposite of the average pattern. Analysts barely moved and a month later their average EPS and revenue forecasts for 2026 and 2027 were all higher by less than 1%, so the rise in the shares was not matched by a similar change in forecasts.

#### Mastercard, 30 April 2026: travel spending slowed sharply in April

**Result.** Net revenue grew 12% and adjusted EPS 18%, both before currency, and both beat consensus. Value-added services grew 18% ([release](https://www.sec.gov/Archives/edgar/data/1141391/000114139126000029/ma03312026-exx991xearnings.htm)).

**What moved the score.** “Conflict” was used 9 times, against none in the four earlier calls, and accounts for about half of the rise. It refers to the Middle East and its effect on travel. “Threat” (5) and “fraud” (4) mostly describe security products Mastercard sells.

**What management said.** Darrin Peller (Wolfe Research) asked how to adjust cross-border growth for the holidays and the portfolio changes. Sachin Mehra, the CFO: “Because that 8% number that you see there going down to 2% growth is driven by primarily 3 things. Number one, conflict, number two, portfolio shifts, number three, the timing of Easter, right, and Ramadan.”

**Guidance.** Net revenue growth for 2026, before currency, was held at the high end of low double digits. Operating expense growth moved up slightly, from the low end of low double digits in January to low double digits. Second quarter revenue growth was guided to the low end of low double digits.

**The debate.** Cross-border travel growth fell from 8% in the first quarter to 2% in the first 4 weeks of April. How much of that will reverse? The full year guidance assumes the conflict ends in the second quarter. The portfolio changes “will stay with us for quarters”, in Mehra’s words, so that part should last longer. The forecast line to check is cross-border assessments.

**What followed.** The shares fell 7.0% against SPY over two days, then beat it by 10.3% over days 2 to 60. The first move fits the average pattern and the second more than reversed it. Analysts did not cut their forecasts. A month later their average EPS and revenue forecasts for 2026 and 2027 were all higher, by less than 0.5%.

#### Eli Lilly, 5 August 2026: strong volumes, with lower prices ahead

**Result.** Revenue grew 48% to $23bn. Non-GAAP EPS was $8.38 after a $3.03 charge for acquired research. Both beat consensus. Volume rose 60% and realised prices fell 13%. Mounjaro and Zepbound together brought in $14.9bn.

**What moved the score.** The Q&A had 6 negative words in 3,816. Part of the fall comes from the comparison. The August 2025 call discussed trial results with words such as “disclosed”, “discontinuation” and “adverse”, and these dropped out.

**What management said.** Umer Raffat (Evercore) asked whether Zepbound’s higher net price would last now that CVS covers it again. Lucas Montarce, the CFO: “So expect that price will actually go down for sure because of this, but it’s very much embedded in our guide and it’s basically reset on, again, our expectations.” The word list finds nothing negative in that answer.

**Guidance.** Revenue for 2026 rose to $85bn to $87bn, from $82bn to $85bn in April. The non-GAAP performance margin rose to 49% to 50.5%, from 47% to 48.5%. Non-GAAP EPS went from $35.5 to $37 to a range of $35.5 to $36.5, after absorbing the $3.03 research charge.

**The debate.** Can volume keep outrunning price as access widens, and can Foundayo, the new pill, speed up after a slow start? The forecast lines to check are U.S. net price and Foundayo revenue, which was $98mn in its first quarter.

**What followed.** The shares beat SPY by 7.1% over two days and by a further 15.0% over days 2 to 60. That fits the average pattern, but a large beat and raised guidance arrived at the same time and are the more likely reason. A month later analysts’ average forecasts were clearly higher: EPS by about 6% for 2026 and 5% for 2027, and revenue by about 3% for both years.

#### JPMorgan, 13 January 2026: calm words around a large rise in costs

**Result.** Net income was $13bn and EPS $4.63, or $5.23 before a $2.2bn reserve for the Apple Card portfolio. EPS and revenue both missed consensus. Managed revenue grew 7%, with Markets revenue up 17% and investment banking fees down 5% ([release](https://www.jpmorganchase.com/content/dam/jpmc/jpmorgan-chase-and-co/investor-relations/documents/quarterly-earnings/2025/4th-quarter/d868c7ef-1670-465d-ba75-c2b36ddbcc6b.pdf)).

**What moved the score.** The low score comes from words that disappeared. “Volatility”, “unemployment”, “downturn” and “recession” were all used in the 2025 calls and not in this one. The Q&A still had 52 negative words, several of them in answers about proposed limits on credit card interest rates.

**What management said.** John McDonald (Truist) asked what a cap on credit card rates would mean. Jeremy Barnum, CFO: “And in a world where price controls make it no longer a good business, that would present a significant challenge clearly” ([transcript](https://www.jpmorganchase.com/content/dam/jpmc/jpmorgan-chase-and-co/investor-relations/documents/quarterly-earnings/2025/4th-quarter/jpm-4q25-earnings-call-transcript.pdf)).

**Guidance.** Net interest income excluding Markets for 2026 was held at about $95bn. Adjusted expense was guided to about $105bn. In October management had called a consensus of about $100bn “a little bit low”. The card charge-off rate was put at about 3.4%, from about 3.3% for 2025.

**The debate.** Will about $9bn of extra expense earn its return? Mike Mayo (Wells Fargo) asked for more detail, and Jamie Dimon replied that shareholders would have to trust him. The forecast line to check is 2026 expense, then card revenue if a rate cap became law.

**What followed.** The shares fell 4.5% against SPY over two days, then beat it by 2.9% over days 2 to 60. A calm score came with a miss and a fall, against the average pattern. By early February analysts’ average forecasts for 2026 and 2027 had still risen, by between 2% and 3% for EPS and between 1% and 2% for revenue. The higher cost guidance did not lead them to expect lower earnings.

### The other six calls

These shorter readings cover every passage in the Q&A that contains a negative word.

Table 5. Short readings, 2026

| Company and call | What the words were about | Reading |
| --- | --- | --- |
| Exxon Mobil, 1 May | The closed Strait of Hormuz, damaged gas plants in Qatar and a possible limit on exports | Investigate: how long will the Qatar plants be out? |
| Amgen, 3 February | Mostly medical: disease burden, weight loss, prevention. One answer covered a request to withdraw Tavneos | Disregard the score, apart from Tavneos |
| Johnson & Johnson, 21 January | Talc litigation and clinical vocabulary | Investigate: the cost of the talc cases |
| Thermo Fisher Scientific, 23 July | 4 negative words, against 9 to 16 in the four earlier calls. Management described demand picking up | Supports the thesis |
| Palantir, 4 May | 17 negative words, several about competitors. “Our biggest problem” was too much U.S. demand | Disregard the score |
| Apple, 30 July | 1 negative word, while analysts asked about supply limits, memory costs and slower growth in the September quarter | Investigate: supply and memory costs |

### Checks on the 2026 list

Scaling each company by its own variability would replace Johnson & Johnson with UnitedHealth and Palantir with Meta. Ranking on net tone, which also counts positive words, would change more: Dell and CrowdStrike become the two most negative, and Philip Morris drops to 26th. Mastercard and Amgen are in the most negative five under every version, and Eli Lilly and Thermo Fisher in the least negative five. Those four are the sturdier names. Philip Morris leads the list only when negative words are counted alone.

### The same rule applied to 2025

#### How they were chosen

The ranking uses each company’s average unexpected negativity over its 2025 calls. The call examined for each company is its single most extreme one in the direction that put it on the list.  Appendix F gives the full rule, which was saved before the ranking was calculated.

The second group is not called “most positive”. A low score means fewer negative words than usual, which is a weaker statement. On a measure that also counts positive words, Texas Instruments ranks 10th most negative of the 53, and Nvidia, on the negative list here, comes out better than its own average.

**Table 6. Tone and share price, calls held in 2025**

| Company | Average unexpected negativity, 2025 (SD) | Call examined | That call (SD) | Two-day return vs SPY | Days 2 to 60 vs SPY | What moved the score |
| --- | --- | --- | --- | --- | --- | --- |
| **Most negative** |  |  |  |  |  |  |
| JPMorgan | +1.13 | Q1 2025, 11 April | +3.10 | +0.6% | +5.9% | Economy, credit risk |
| Palantir | +0.94 | Q3 2025, 3 November | +1.60 | −8.6% | −24.4% | Vocabulary |
| Palo Alto Networks | +0.63 | FQ3 2025, 20 May | +1.64 | −2.5% | −14.4% | Mostly vocabulary |
| American Express | +0.58 | Q1 2025, 17 April | +1.29 | −1.9% | +6.3% | Analysts’ credit questions |
| Nvidia | +0.49 | FQ1 2026, 28 May | +1.10 | 0.0% | +20.3% | China export limits, vocabulary |
| **Least negative** |  |  |  |  |  |  |
| Philip Morris | −0.99 | Q3 2025, 21 October | −1.58 | −0.1% | +7.8% | Earlier supply and illicit-trade topics dropped out |
| Gilead | −0.71 | Q2 2025, 7 August | −0.89 | +8.6% | −5.1% | Launch optimism; “prevention” miscounted |
| Johnson & Johnson | −0.55 | Q2 2025, 16 July | −2.02 | +4.2% | +9.9% | Fewer words about challenges and litigation |
| Texas Instruments | −0.52 | Q2 2025, 22 July | −1.29 | −14.5% | −8.6% | “Decline” vanished |
| Amgen | −0.51 | Q4 2024, 4 February | −1.10 | +2.5% | +1.1% | “Loss” (weight loss) vanished |

*SD = standard deviations of 0.2112 points. Days 2 to 60 are trading days. All ten examined calls followed a beat on both EPS and revenue consensus.*

![Figure 4. Tone and two-day return, 40 calls](figures/fig4_forty_calls_2025.png)

*Figure 4. All 40 usable 2025 calls of the ten companies.*

The ranking did not sort the returns. Across their 20 calls, the five most negative companies averaged −0.10% against SPY over two days and the five least negative +0.33%. Over days 2 to 60 the averages were +2.4% and +2.3%. All 10 examined calls followed beats, and the two day reactions still ran from −14.5% to +8.6%. 40 calls are far too few to test anything. They are enough to show how much noise surrounds an average effect of a third of a point.

#### The assessments

Each note reads the call as of its date in 2025. They illustrate how the framework would direct research. They are not recommendations, and later events are not reflected.

Table 7 separates the tone ranking from the reading of the call. It names the forecast line to check and shows what management said on the next call. The readings and forecast lines were set out after those next calls were known, so the last column does not test them.

**Table 7. From flag to forecast**

| Company and call | Tone ranking | Reading of the call | Forecast line to check | What the next call said |
| --- | --- | --- | --- | --- |
| JPMorgan, April 2025 | Most negative | Investigate: risk from the economy | Loan loss reserves, investment banking fees | **Eased.** The bank gave the adverse scenarios lower odds, and its banking outlook was “notably more upbeat” |
| Palantir, November 2025 | Most negative | Disregard the score: vocabulary | None from tone | **Growth continued. Management guided to 61% revenue growth for 2026** |
| Palo Alto Networks, May 2025 | Most negative | Disregard most of the score; ask about April | Billings and timing of deals | **Not answered directly.** Contracted revenue still to be recognised grew 24% |
| American Express, April 2025 | Most negative | Investigate: small business spending | Card spending by small firms, credit losses | **Partly borne out.** Small firms were “a little bit more circumspect”. Credit held up and guidance was reaffirmed |
| Nvidia, May 2025 | Most negative | Investigate: sales to China | China data centre revenue | **Answered.** “We have not included H20 in our Q3 outlook” |
| Philip Morris, October 2025 | Least negative | Investigate despite the calm score: promotion costs | ZYN pricing, operating margin | **Partly answered (6 February 2026). Promotion lowered ZYN’s contribution in the second half of 2025, but its gross margin stayed above the average for IQOS** |
| Gilead, August 2025 | Least negative | Supports the thesis, once the score is corrected | Yeztugo sales | **Answered.** The 75% coverage goal was met nearly three months early |
| Johnson & Johnson, July 2025 | Least negative | Supports the thesis | Second-half sales growth, operating margin | **Borne out on sales.** Sales guidance rose by about another $300mn; EPS guidance was held |
| Texas Instruments, July 2025 | Least negative | Investigate despite the calm score: demand pulled forward | Industrial revenue, gross margin | **Worry gained support.** Industrial sales in China did not grow on the quarter, though they were still up about 40% on the year, and the recovery ran “at a slower pace than prior upturns” |
| Amgen, February 2025 | Least negative | Disregard the score: vocabulary | Denosumab sales | **Too early to say.** Prolia sales still grew 10% |

“Investigate” marks an interesting stock: the call raises a specific question worth looking into before a buy recommendation is made. The answer could strengthen the case or weaken it. JPMorgan, American Express, Nvidia, Philip Morris and Texas Instruments are in this group. Texas Instruments was first marked “Thesis may change”. That was softened on review: the call raised a question about demand while still guiding to growth, and analysts’ forecasts did not fall materially in the month that followed. Tone alone is not a reason to buy or sell any of them.

**JPMorgan (flag confirmed: macro).** See section 4. *Next question for the analyst:* how much further would reserves rise if the unemployment assumption moved another half point?

**Palantir (flag rejected: vocabulary).** See section 4. *Next question:* none from tone. With guidance and forecasts up and the shares down, the debate was about something this measure does not capture, and valuation is the obvious place to look.

**Palo Alto Networks (flag mostly rejected).** “Threat” and “incident” are what the company sells protection against. One passage does deserve attention. Asked about the quarter, Nikesh Arora said: “April was an anomalous month. I think we’re back to normal, in a way.” He added that, with the tariff debate, “It was not an easy quarter to execute.” The company kept its FCF margin targets of at least 37% for the next two fiscal years. *Next question:* did the April deals close, or slip? The company was flagged again in November 2025 (+1.38), when the shares fell 8.1% in 2 days. That makes it a better candidate for work than the May call alone suggests.

**American Express (flag confirmed, answered well).** See section 4. *Next question:* does small business spending hold once customers have finished stocking up ahead of tariffs?

**Nvidia (weak flag, one real issue).** The score rests on 10 negative words. Several come from descriptions of AI models solving “problems”. A few describe US limits on chip sales to China, which management treated plainly: a $4.5bn charge, $8bn of revenue lost from the Q2 outlook, and a market it put at close to $50bn that it could no longer serve. Jensen Huang said the limits “pretty much make it impossible for us to reduce Hopper any further for any productive use”. Guidance was still $45bn for the quarter. *Next question:* what is in the model for China, and is it zero?

**Philip Morris (low score, high caution).** The lowest average in the ranking, because illicit trade, disruption and “difficult” faded from the conversation. The Q3 call itself was contentious. Most of the questions were about discounting on ZYN nicotine pouches, a $100mn cost of promotion and a trimmed operating income growth range, even as EPS guidance rose. On promotion strategy, Emmanuel Babeau said: “I’m not going to discuss how relevant is our commercial policy.” *Next question:* what does ZYN earn at the new, higher level of promotion that management now calls normal?

**Gilead (positive reading confirmed, once corrected).** Without “prevention” the score would have been lower still. Management raised product sales guidance (excluding Veklury) by $0.5bn and HIV growth to about 3% from flat. It declined to raise expectations for the new HIV prevention drug, Yeztugo, only 6 weeks after launch. Johanna Mercier tied that to insurance coverage: “we really need to see the number of covered lives increase over the next quarter or two”. *Next question:* the coverage milestones management volunteered, 75% at 6 months and 90% at 12.

**Johnson & Johnson (positive reading confirmed).** The least negative of the 40 calls, and the content matches. Sales guidance rose by $2bn and EPS guidance by $0.25, and management committed to $55bn of US investment over 4 years. Joseph Wolk said growth in 2026 should be better than in 2025 “based on what we know today”. He held back on margins, citing tariffs and Medicare changes. *Next question:* is the second half acceleration in consensus, and what margin does it assume?

**Texas Instruments (low score misleading).** See section 4. *Next question:* how much of Q2 industrial growth in China was early buying?

**Amgen (low score mostly vocabulary).** The previous four calls used “loss” 16 times, in discussions of weight loss. Its absence explains about half of the fall in the score. The tone toward doubters was defensive in places. When an analyst said some obesity programmes had slipped, Robert Bradway replied: “I’m not sure we’d accept the premise.” Capital spending was guided up to about $2.3bn for 2025, from $1.3bn. *Next question:* how steep is the denosumab decline as biosimilars arrive, which management placed towards the back end of the year?

#### Checks on the list

Scaling each company by its own variability would replace Nvidia with Meta and Amgen and Texas Instruments with Disney and Home Depot. Ranking on net tone would change more: Intel becomes the most negative, Palantir, American Express, JPMorgan and Palo Alto stay in the top 6, and Nvidia drops to 47th. Names that appear under every version (JPMorgan, Palantir, Palo Alto and American Express) are the sturdier ones.

## 6. Using tone in stock selection

The evidence supports tone as one input into deciding what to read and which assumption to question. Four steps after each call would put it to use.

1. **Screen.** Compute unexpected negativity. Look first at calls in the most negative fifth, about +0.7 standard deviations and above in this sample.
2. **Attribute.** List the words that moved the score. In the ten cases here this changed the reading of about half of the scores.
3. **Read for what changed.** Compare guidance, capital expenditure plans and stated risks with the previous call. Note which questions were asked repeatedly and whether the answers contained a number.
4. **Decide whether the thesis moves.** Name the forecast line affected: revenue growth, margins, working capital, capital expenditure, cash flow or credit losses. Then name what would settle it next quarter. If no line changes, the flag is closed.

**Table 8. Combining the signals: what each pattern might suggest**

| Pattern | Research response | Example |
| --- | --- | --- |
| More negative tone, cautious guidance, repeated questions left unanswered | Strongest case for a short idea or an estimate cut. Look for what consensus still assumes | None of the ten examined calls fits fully |
| More negative tone, guidance held, risk quantified | Possible long idea if the shares have sold off on the wording | American Express, April 2025 |
| More negative tone from outside events | Look sideways: which peers are more exposed? | JPMorgan, April 2025 |
| Calm wording, guidance for slower growth, analysts pressing on tone | Treat as a possible warning, and check whether forecasts move | Texas Instruments, July 2025 |
| Calm wording, guidance raised, limits stated openly | Supports an existing long thesis | Johnson & Johnson, July 2025 |
| Score driven by product or industry vocabulary | Discard the score | Palantir; Gilead; Amgen |

Only the first signal, unexpected negativity, has been tested in this project. The combinations are ideas that arose from reading 10 calls whose outcomes were then looked up, so they need testing on calls that have not been read. Costs, turnover, position size and the time between the call and the next tradable price have not been examined either. Nothing here shows that a portfolio built on these patterns would make money.

For a coverage analyst the likely benefit is attention. During the busiest weeks of reporting season, a score available minutes after a transcript arrives can say which of 30 calls to read tonight, and the word list says where to start.

## 7. Limits and what comes next

**What is established.** Among the 46 companies held out for the test, gloomier Q&As went with weaker two day returns, beyond the EPS and revenue surprises, over calls held 2007 to 2025.

**What remains exploratory.** The 53 company and combined results, the fifths in Figure 1, the 10 company ranking, and all readings of guidance, confidence, defensiveness and investment intentions.

**What limits both:**

- *Timing.* Most companies publish results and hold the call the same evening. With daily prices, the reaction to the Q&A cannot be separated from the reaction to guidance in the release, which the model does not control for. Texas Instruments is a case in point.
- *Selection.* The companies were chosen because they were worth at least $200bn in November 2026. They are winners by construction, so average returns against SPY are flattering, and the results may not carry over to smaller companies.
- *Meaning.* The dictionary cannot read context. A new chief executive can also shift the score with no change in the business.
- *The new data.* Calls held January to September 2026 are about 5% of the total. On their own they could not detect an effect of the size reported here.

**What is being looked into now.** The largest weakness of a word count is that it cannot say what a word refers to. The next stage tests whether a language model can. It starts with five labels: the source of the negative words, the response to a challenge, uncertainty, guidance and capital expenditure. The model’s labels are compared with the author’s own or with published figures, and a label is kept only if it passes a mark set in advance (Appendix E). The labels that pass then have to explain returns or estimate changes that the word count and the reported surprise do not, on calls that were not used to design them. The next stage will also score the calls with a word list adjusted by sector, and compare tone with changes in management’s guidance for a small group of companies. A second report will give the results, including any labels that fail.

## 8. Conclusion

At the largest US companies, a Q&A that is gloomier than usual goes with a slightly weaker share price over two days. The effect is small and the evidence for it is moderately strong among the 46 companies held out for the test. Across all 53, with calls up to September 2026, the range just includes 0. Nothing here shows that it lasts, or that it foretells earnings.

The more practical finding came from reading the calls behind the scores. Half of the most unusual scores in 2025 were distorted by vocabulary, one calm score came with the largest two day fall of the 10, and the loudest warning came from a bank whose own guidance had barely moved. By the next call that warning had eased, while the demand worry behind Texas Instruments’ calm score had gained support. A tone score earns its place in a research process when someone asks which words moved it and whether they change a forecast.

## 9. How the study was done

### Companies

A mega cap is generally defined as a company with a market value of $200bn or more (FINRA, 2022). The starting point was every S&P 500 mega cap on 30th November 2026, taken from a Capital IQ screen that returned 53 companies. Berkshire Hathaway holds no quarterly calls, which left 52. A later export showed the screen had missed Wells Fargo, which qualified. It was added afterwards as an exploratory extension, making 53. The match with the original count of 53 is a coincidence; the two sets are different.

### Developing and validating the method

The method was built on 6 companies: Apple, Microsoft, Nvidia, Amazon, Meta and Tesla. That phase was used to settle the cleaning rules, the choice of the Q&A over the prepared remarks, the four call baseline and the treatment of “question”. It was also used to check the 20 most extreme scores by hand and to plan the size of the main test. Because outcomes for these six had been seen, they were kept out of the confirmatory test, which ran on the other 46. A summary of the development results is in Appendix D.

### Transcripts and scoring

Most transcripts come from a public dataset on Hugging Face, fixed at one version. Gaps were filled from Capital IQ. The score counts only management’s words in the Q&A, leaves out legal boilerplate and pleasantries, and requires at least 200 words. The negative share is compared with the average of the previous four eligible calls, the oldest no more than 500 days earlier.

### Outcomes and model

Day 0 is the first trading session that opens after the call. Returns are the share price return minus SPY’s. EPS and revenue surprises use Capital IQ consensus just before the release. Each regression compares a company with itself and controls for both surprises, the return over the 59 trading days before the call, the usual level of negativity and the length of the Q&A. Standard errors allow for shocks that hit many companies in the same quarter (Driscoll and Kraay, 1998), and the confirmatory p values are adjusted for testing four outcomes (Holm, 1979).

The forecast changes in section 4 use Capital IQ mean estimates for JPMorgan, Texas Instruments and Palantir. Two dates were set for each call: the last trading day before it and about 30 days after it. Where Capital IQ showed no figure for a date, the last one available before that date was used. The figures are dated 9th April and 9th May 2025 for JPMorgan, 21st July and 31st July 2025 for Texas Instruments, and 28th October and 3rd December 2025 for Palantir. The Texas Instruments figure of 31st July was still the latest on 21st August. The four 2026 case studies in section 5 use the same source and the same rule, read from the Capital IQ consensus chart. The later figures are dated 20th May for Philip Morris, 29th May for Mastercard, 4th September for Eli Lilly and 4th and 5th February for JPMorgan. Only rounded changes are shown, because the estimates themselves are licensed.

### What changed along the way

**Table 9. Changes to data and method since the rules were frozen**

| Change | Why | Effect |
| --- | --- | --- |
| Capital IQ legal notice removed from 31 transcripts, study rerun | A conversion error had counted the notice as management speech | 46 companies: −0.37 before, −0.34 after. The corrected run is the result of record |
| Wells Fargo added (exploratory) | Missed by the original screen | 46 companies plus Wells Fargo: −0.37. All 53: −0.31 |
| 37 transcripts repaired: 25 previously left out, 12 previously misread | Speaker labels or Q&A boundaries were missing or wrong | See Appendix B. Used in the combined result only; the confirmatory result is untouched |
| Three transcripts from 2005 and early 2006 added as history | They allow one more call each for Disney, Oracle and Microsoft to be scored | Three extra calls |
| Calls held January to September 2026 added | Extends the study | **Combined two day estimate, with the repairs and early transcripts: −0.34 for the original 46, −0.28 for all 53. The other three outcomes stay inconclusive** |

The effect of the first 21 repairs on past results was known before the decision to use them. The reason for using them is that the repaired text is the correct text. All repairs were included, whichever way they moved the result.

### Reproducing it

Code, dictionary fingerprint, frozen design documents and aggregate results are in the project repository. Transcript text and consensus data are licensed and are not published.

## References

Davis, A.K., Ge, W., Matsumoto, D. and Zhang, J.L. (2015) ‘The effect of manager-specific optimism on the tone of earnings conference calls’, *Review of Accounting Studies*, 20(2), pp. 639-673. [doi.org/10.1007/s11142-014-9309-4](https://doi.org/10.1007/s11142-014-9309-4)

Driscoll, J.C. and Kraay, A.C. (1998) ‘Consistent covariance matrix estimation with spatially dependent panel data’, *Review of Economics and Statistics*, 80(4), pp. 549-560. [doi.org/10.1162/003465398557825](https://doi.org/10.1162/003465398557825)

Druz, M., Petzev, I., Wagner, A.F. and Zeckhauser, R.J. (2020) ‘When managers change their tone, analysts and investors change their tune’, *Financial Analysts Journal*, 76(2), pp. 47-69. [doi.org/10.1080/0015198X.2019.1707592](https://doi.org/10.1080/0015198X.2019.1707592)

FINRA (2022) *Market Cap Explained*, 30 September. [finra.org/investors/insights/market-cap](https://www.finra.org/investors/insights/market-cap)

Holm, S. (1979) ‘A simple sequentially rejective multiple test procedure’, *Scandinavian Journal of Statistics*, 6(2), pp. 65-70. [jstor.org/stable/4615733](https://www.jstor.org/stable/4615733)

Huang, A.H., Wang, H. and Yang, Y. (2023) ‘FinBERT: a large language model for extracting information from financial text’, *Contemporary Accounting Research*, 40(2), pp. 806-841. [doi.org/10.1111/1911-3846.12832](https://doi.org/10.1111/1911-3846.12832)

Loughran, T. and McDonald, B. (2011) ‘When is a liability not a liability? Textual analysis, dictionaries, and 10-Ks’, *Journal of Finance*, 66(1), pp. 35-65. [doi.org/10.1111/j.1540-6261.2010.01625.x](https://doi.org/10.1111/j.1540-6261.2010.01625.x)

Matsumoto, D., Pronk, M. and Roelofsen, E. (2011) ‘What makes conference calls useful? The information content of managers’ presentations and analysts’ discussion sessions’, *The Accounting Review*, 86(4), pp. 1383-1414. [doi.org/10.2308/accr-10034](https://doi.org/10.2308/accr-10034)

Price, S.M., Doran, J.S., Peterson, D.R. and Bliss, B.A. (2012) ‘Earnings conference calls and stock returns: the incremental informativeness of textual tone’, *Journal of Banking & Finance*, 36(4), pp. 992-1011. [doi.org/10.1016/j.jbankfin.2011.10.013](https://doi.org/10.1016/j.jbankfin.2011.10.013)

*Company calls quoted.* Q2 2025: Texas Instruments (22nd July 2025), Johnson & Johnson (16th July 2025), Gilead (7th August 2025). Q1 2025: JPMorgan (11th April 2025), American Express (17th April 2025). Q3 2025: Palantir (3rd November 2025), Philip Morris (21st October 2025). Fiscal Q3 2025: Palo Alto Networks (20th May 2025). Fiscal Q1 2026: Nvidia (28th May 2025). Q4 2024: Amgen (4th February 2025). JPMorgan, American Express and Amgen come from the Hugging Face dataset; the other seven from Capital IQ. 2026 calls: JPMorgan (13th January 2026), Philip Morris (22nd April 2026), Mastercard (30th April 2026), Palantir (4th May 2026) and Eli Lilly (5th August 2026). Next calls quoted in Table 7: JPMorgan (15th July 2025), American Express (18th July 2025), Nvidia (27th August 2025) and Texas Instruments (21st October 2025), all from Capital IQ; Palantir (2nd February 2026).

## Appendix A. How many companies and calls

|  | Original 46 | All 53 |
| --- | --- | --- |
| Companies in the finished study | 46 | 53 (46, the six development companies and Wells Fargo) |
| Calls in the two-day test, finished study (January 2007 to December 2025) | 2,660 | 3,128 |
| Calls in the volatility and earnings tests, finished study | 2,874 | 3,342 |
| Two-day test after 37 repairs and three early transcripts (from 9 November 2006) | 2,692 | 3,161 |
| Volatility and earnings tests after repairs | 2,906 | 3,375 |
| Calls held January to September 2026 in the update | **138, making 2,830 in the combined two day test** | 159, making 3,320. Every call was usable for every outcome |

- The 37 repairs do not add 37 calls. Twelve replace calls that were already counted. The other 25 are newly readable, some of them serve only as history, and each can also make later calls testable.
- The past call file has 3,615 rows for 53 companies. No company has two rows for the same date.
- The two day test has fewer calls than the others because the reaction day is ambiguous for some calls: 214 in the original 46.
- One row in the final file has the two day return and the score but lacks a control, so descriptive counts show 3,162 where the regression uses 3,161.
- The first quarter covered, October to December 2006, contains calls from two companies only.

## Appendix B. All four outcomes, with and without the repairs

**Per one standard deviation (0.2112 points) more negative wording, 95% range**

| Outcome | Sample | Finished study | With repairs and early transcripts | Combined to September 2026 |
| --- | --- | --- | --- | --- |
| Two day return, points | 53 | −0.31 (−0.54 to −0.08) | −0.32 (−0.55 to −0.09) | −0.28 (−0.57 to +0.01) |
|  | 46 | −0.34 (−0.59 to −0.10) | −0.36 (−0.59 to −0.12) | −0.34 (−0.56 to −0.13) |
| Return, days 2 to 60, points | 53 | +0.39 (−0.01 to +0.78) | +0.37 (−0.03 to +0.77) | +0.35 (−0.05 to +0.74) |
|  | 46 | +0.37 (−0.15 to +0.90) | +0.35 (−0.18 to +0.87) | +0.32 (−0.08 to +0.71) |
| Volatility, % | 53 | −0.4 (−1.5 to +0.7) | −0.5 (−1.6 to +0.7) | −0.5 (−1.6 to +0.6) |
|  | 46 | −0.7 (−1.8 to +0.5) | −0.7 (−1.9 to +0.4) | −0.8 (−1.9 to +0.4) |
| Next EPS surprise, basis points of price | 53 | −0.8 (−2.9 to +1.2) | −0.8 (−2.9 to +1.2) | −0.8 (−2.8 to +1.2) |
|  | 46 | −0.3 (−2.7 to +2.1) | −0.3 (−2.7 to +2.1) | −0.3 (−2.6 to +2.0) |

*Only the 46 company finished-study figures were preregistered. The finished study column for the 53 uses that sample’s own standard deviation for the last three outcomes, which is within 2% of 0.2112. In the combined column, ranges for the two day return with 53 companies and for days 2 to 60 with 46 are grouped by company, because the study’s usual method narrowly missed the accuracy mark set in advance (92.7% and 92.9% against 93%). With the usual method those two ranges would be −0.51 to −0.06 and −0.20 to +0.83.*

**Calls held January to September 2026 on their own**

| Outcome | 53 companies, 159 calls | Original 46, 138 calls |
| --- | --- | --- |
| Two day return, points | +0.82 (−1.09 to +2.72) | +0.51 (−1.52 to +2.53) |
| Return, days 2 to 60, points | −0.77 (−4.45 to +2.91) | −0.80 (−7.31 to +5.71) |
| Volatility, % | −1.2 (−5.2 to +2.9) | −2.1 (−6.4 to +2.2) |
| Next EPS surprise, basis points of price | +0.1 (−2.2 to +2.5) | −0.3 (−2.8 to +2.2) |

These figures are descriptive. The two day estimate has the opposite sign to the main result, but every range includes 0 and also includes the finished study’s estimate, so the 2026 calls neither support nor contradict it. The period covers neither a full year nor the last twelve months, and the January calls mostly report late 2025.

**Side checks on the combined two day result, points**

| Version | 53 companies | Original 46 |
| --- | --- | --- |
| Main | −0.28 (−0.57 to +0.01) | −0.34 (−0.56 to −0.13) |
| Without the early transcripts | −0.29 (−0.58 to +0.00) | −0.35 (−0.56 to −0.13) |
| Past calls as first recorded | −0.28 (−0.56 to +0.01) | −0.33 (−0.55 to −0.11) |
| Separate average for each 2026 quarter | −0.29 (−0.58 to +0.00) | −0.34 (−0.55 to −0.12) |
| Without 2026 calls that needed a PDF | −0.30 (−0.59 to −0.01) | −0.35 (−0.57 to −0.14) |
| Without 2026 calls that needed the page header rule | −0.27 (−0.56 to +0.02) | −0.32 (−0.55 to −0.10) |

The estimate barely moves. For the 53 companies the range sits so close to 0 that one version excludes it, which is not a finding. In the same checks on the other three outcomes, every range includes 0 except one: without the PDF calls, the days 2 to 60 estimate for the 53 companies is +0.40 (+0.01 to +0.78), the opposite direction to the prediction.

## Appendix C. Robustness of the confirmatory result

| Check on the 46 companies | Two-day estimate, points | Note |
| --- | --- | --- |
| Result of record | −0.34 (−0.59 to −0.10) | p 0.0055; clustered by quarter 0.018; bootstrap by company 0.028; adjusted for four tests 0.022 |
| 17 planned checks | −0.22 to −0.39 | All negative; 16 of 17 with p below 0.05 |
| Counting “question” as negative | −0.22 (−0.52 to +0.07) | p 0.14 |
| Excluding 2008 to 2010 | −0.29 | p 0.039 |
| Dropping one company at a time | −0.25 to −0.39 | All 46 negative with p below 0.05; bootstrap just above 0.05 without Bank of America, Cisco or Palantir |
| Do companies differ? | No clear evidence | Bootstrap p 0.29 |

All 52 companies from the original screen, development companies included, give −0.28 (−0.51 to −0.06). That is not significant after adjusting for four tests (p 0.060).

## Appendix D. Development companies

The development run covered five companies and 325 calls; Tesla had no usable Q&A at the time. It supported none of the four hypotheses. The two-day estimate was +0.14 points with a range from −0.76 to +1.03, nearly four times as wide as the later test. Nvidia had the most positive relationship of any company between gloomier tone and returns, then and in the full sample (+1.85 points). These results shaped two extra questions, whether the effect differs between companies and whether drift differs in 2008 to 2010. Both came back inconclusive on the 46 companies.

## Appendix E. How the contextual labels are being tested

The readings in sections 4 and 5 have not been validated. The test below is under way, and the full scheme and results will be in the second report.

**Method and test.** The first test covers five labels: what each negative word refers to, how management responds to a challenge, how it expresses uncertainty, and the direction of guidance and of capital spending. The model must quote the passage behind each label. The author labels a sample by hand, without seeing the model’s answers or any returns. A label is used only if agreement (kappa) is at least 0.6. One that misses is redefined and tried once more on new passages, then dropped if it misses again. Guidance and capital spending are checked against published figures, and at least 90% must match. All results are reported, including labels that fail. A language model may already know what happened to these companies, so its labels on past calls will not be used to explain returns.

## Appendix F. Rules and data notes for the company section

**Selection rule**, saved before the ranking or any returns were seen: average unexpected negativity over the calendar year; at least three usable calls in a full year, or two for the January to September 2026 list; five highest and five lowest; no substitutions; examine the most extreme call in the relevant direction; returns joined last and shown for every usable call.

**Detailed case studies, 2026 list.** The two highest and two lowest companies get a detailed case study, with no substitutions, and are named before any company’s 2026 return is opened. This was fixed on 24 December 2026, after the 2025 results were known and before any 2026 result. One extra case may be added later and is labelled “chosen after seeing its returns”. The case studies are research ideas, not recommendations to buy or sell.

All 30 calls held January to September 2026: two day return against SPY, with unexpected negativity (SD) in brackets.

| Company | First call | Second call | Third call |
| --- | --- | --- | --- |
| Philip Morris | −2.5% (+0.95) | +9.6% (+2.13) | +3.0% (+0.78) |
| Mastercard | +3.9% (+0.60) | −7.0% (+1.80) | −0.6% (+0.40) |
| Exxon Mobil | −1.7% (+1.25) | −0.3% (+1.42) | −3.4% (−0.13) |
| Amgen | +10.3% (+2.78) | −6.5% (−1.41) | +4.2% (+0.83) |
| Johnson & Johnson | −1.5% (+1.09) | −1.7% (+0.66) | −1.4% (+0.05) |
| Eli Lilly | +4.3% (−1.52) | +11.6% (−1.48) | +7.1% (−1.86) |
| JPMorgan | −4.5% (−1.73) | −4.5% (−0.11) | +2.9% (−0.98) |
| Thermo Fisher Scientific | −4.4% (−0.26) | −8.9% (−0.69) | +9.1% (−1.06) |
| Palantir | −3.4% (−0.21) | −10.7% (−0.93) | +25.3% (−0.66) |
| Apple | +4.3% (+0.31) | +2.1% (−0.68) | −11.3% (−1.08) |

The 2025 calls of that year’s ten companies follow.

**All 40 calls**, with returns, are in [`selected_calls_2025_with_returns.csv`](data/selected_calls_2025_with_returns.csv).

| Company | Two-day return vs SPY: Q1 call | Q2 call | Q3 call | Q4 call |
| --- | --- | --- | --- | --- |
| JPMorgan | +1.1% (+0.60) | +0.6% (+3.10) | −0.9% (−0.49) | −1.0% (+1.29) |
| Palantir | +20.5% (+1.20) | −10.1% (+1.25) | +11.2% (−0.28) | −8.6% (+1.60) |
| Palo Alto Networks | +2.9% (−0.83) | −2.5% (+1.64) | +5.4% (+0.33) | −8.1% (+1.38) |
| American Express | −1.2% (+0.73) | −1.9% (+1.29) | −4.1% (−0.64) | +6.5% (+0.93) |
| Nvidia | −4.5% (−0.57) | 0.0% (+1.10) | −3.9% (+0.74) | −3.6% (+0.67) |
| Philip Morris | +10.9% (+0.24) | −0.1% (−1.30) | −9.7% (−1.32) | −0.1% (−1.58) |
| Gilead | +9.3% (−0.77) | −0.5% (−0.87) | +8.6% (−0.89) | +2.5% (−0.31) |
| Johnson & Johnson | −2.1% (+0.60) | +2.2% (+0.53) | +4.2% (−2.02) | −0.2% (−1.30) |
| Texas Instruments | −5.0% (+1.30) | +4.2% (−0.84) | −14.5% (−1.29) | −4.8% (−1.27) |
| Amgen | +2.5% (−1.10) | −2.2% (−0.70) | −5.8% (−0.12) | +7.2% (−0.13) |

*Columns are the calendar quarters in which the calls were held. Unexpected negativity in brackets, in standard deviations.*

**A scoring difference.** Rescoring 67 calls held in 2024 and 2025 by these ten companies reproduced the study’s figures exactly for 66. For Johnson & Johnson’s call of 16 July 2025, the study counted 3,895 management words and the rescoring counts 3,822. The gap is the length of one analyst’s question, which appears to have been counted as management speech. The negative count is identical and the score would change by about 0.004 points (0.02 standard deviations), so nothing here is affected.

**Quotations** follow the transcripts on the companies’ own websites for JPMorgan, Texas Instruments, Nvidia, Palo Alto Networks and Johnson & Johnson. For Palantir, American Express, Philip Morris, Gilead and Amgen they were checked against a second published transcript.

For the 2026 case studies, JPMorgan’s quotations follow the company’s own transcript, and Mastercard’s and Eli Lilly’s were checked against a second published transcript. Philip Morris is paraphrased because the published transcripts differ slightly.
