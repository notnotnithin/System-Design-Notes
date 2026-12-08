import sys; sys.path.insert(0, sys.argv[1])
from states import *
E = lambda pts, **k: dict(pts=pts, **k)

build("car-rental-states", "Car rental booking states",
 "State machine: a booking is SCHEDULED on reserve, becomes IN_USE when the trip starts and COMPLETED when the vehicle is submitted, or CANCELLED from SCHEDULED.",
 900, 360,
 [S("SCHEDULED",80,120), S("IN_USE",360,120), S("COMPLETED",640,120,True), S("CANCELLED",80,260)],
 [E([(160,70),(160,120)]), E([(240,156),(360,156)]), E([(520,156),(640,156)],accent=True), E([(800,156),(840,156)]),
  E([(160,192),(160,260)]), E([(240,296),(320,296)])],
 starts=[(160,64)], ends=[(848,156),(328,296)],
 labels=[("RESERVE",168,89,False),("START TRIP",268,134,False),("SUBMIT VEHICLE",537,134,True),("CANCEL",168,220,False)])

build("seat-booking-states", "Seat booking states",
 "State machine: a seat is AVAILABLE, becomes LOCKED on lockSeats, then BOOKED when payment succeeds or back to AVAILABLE when payment fails.",
 900, 260,
 [S("AVAILABLE",80,120), S("LOCKED",360,120), S("BOOKED",640,120,True)],
 [E([(160,70),(160,120)]), E([(240,144),(360,144)]), E([(360,168),(240,168)],dash=True), E([(520,156),(640,156)],accent=True), E([(800,156),(840,156)])],
 starts=[(160,64)], ends=[(848,156)],
 labels=[("LOCK SEATS",268,122,False),("PAYMENT FAILED",257,178,False),("PAYMENT OK",548,134,True)])

build("vending-machine-states", "Vending machine states",
 "State machine: Idle moves to HasMoney on the insert coin button, then to Selection, then to Dispense and back to Idle; refunds return to Idle.",
 960, 420,
 [S("Idle",80,120), S("HasMoney",360,120), S("Selection",640,120), S("Dispense",640,300,True)],
 [E([(50,156),(80,156)]), E([(240,144),(360,144)]), E([(360,168),(240,168)],dash=True), E([(520,156),(640,156)]),
  E([(408,192),(408,216),(472,216),(472,192)]), E([(676,192),(676,216),(724,216),(724,192)]),
  E([(768,192),(768,300)],accent=True), E([(720,120),(720,80),(120,80),(120,120)],dash=True), E([(640,336),(160,336),(160,192)])],
 starts=[(44,156)],
 labels=[("INSERT BUTTON",260,122,False),("REFUND",279,178,False),("START SELECT",543,134,False),("INSERT COIN",406,224,False),
  ("NOT ENOUGH",668,224,False),("ENOUGH MONEY",776,240,True),("REFUND",399,58,False),("RETURN CHANGE",360,314,False)])

build("atm-states", "ATM states",
 "State machine: Idle moves to HasCard on card insert, then to SelectOperation on a correct PIN, then to CashWithdrawal or CheckBalance, and returns to Idle with the card.",
 1000, 440,
 [S("Idle",80,120), S("HasCard",360,120), S("SelectOperation",640,120), S("CashWithdrawal",440,300,True), S("CheckBalance",760,300)],
 [E([(50,156),(80,156)]), E([(240,144),(360,144)]), E([(360,168),(240,168)],dash=True), E([(520,156),(640,156)]),
  E([(692,192),(692,246),(520,246),(520,300)],accent=True), E([(748,192),(748,246),(840,246),(840,300)]),
  E([(440,336),(188,336),(188,192)]), E([(840,372),(840,396),(132,396),(132,192)])],
 starts=[(44,156)],
 labels=[("INSERT CARD",266,122,False),("WRONG PIN",271,178,False),("CORRECT PIN",546,134,False),("WITHDRAW",580,224,True),
  ("BALANCE",770,224,False),("CASH + CARD",280,314,False),("BALANCE + CARD",437,404,False)])

build("order-states", "Order states",
 "State machine: an order is Placed, becomes Paid on payment success or CANCELLED, then Paid orders are DELIVERED or UNDELIVERED, and DELIVERED orders can be RETURNED.",
 980, 380,
 [S("Placed",60,120,w=140), S("Paid",300,120,w=140), S("DELIVERED",540,120,True,w=140), S("RETURNED",780,120,w=140),
  S("CANCELLED",60,280,w=140), S("UNDELIVERED",300,280,w=140)],
 [E([(130,70),(130,120)]), E([(200,156),(300,156)]), E([(440,156),(540,156)],accent=True), E([(680,156),(780,156)]),
  E([(130,192),(130,280)]), E([(370,192),(370,280)])],
 starts=[(130,64)],
 labels=[("PAYMENT OK",218,134,False),("NOT DELIVERED",378,230,False)])

for slug,title,ok,bad,okl,badl in [
  ("payment-txn-states","Payment transaction states","SUCCESS","FAILURE","CALLBACK","CALLBACK"),
  ("payment-processor-states","Payment processor states","SUCCESS","DENIED","APPROVES","REJECTS")]:
    start_lbl = [("VALIDATE, SAVE",178,118,False)] if slug.startswith("payment-txn") else []
    w1 = int(len(okl)*5.44+10); w2 = int(len(badl)*5.44+10)
    build(slug, title,
     f"State machine: a transaction starts PENDING and ends {ok} or {bad} when the processor responds.",
     720, 360,
     [S("PENDING",80,160,w=180), S(ok,420,80,True), S(bad,420,240)],
     [E([(170,94),(170,160)]), E([(260,184),(330,184),(330,116),(420,116)],accent=True), E([(260,208),(350,208),(350,276),(420,276)])],
     starts=[(170,88)],
     labels=start_lbl+[(okl,375-w1//2,94,True),(badl,385-w2//2,286,False)])

build("meeting-response-states", "Meeting invite response states",
 "State machine: an invite starts NOT_RESPONDED and can become ACCEPTED, DECLINED or TENTATIVE; a TENTATIVE reply can later become ACCEPTED or DECLINED.",
 960, 400,
 [S("NOT_RESPONDED",80,200,w=200), S("TENTATIVE",420,200,w=200), S("ACCEPTED",760,100,True), S("DECLINED",760,300)],
 [E([(140,94),(140,200)]), E([(280,236),(420,236)]), E([(220,200),(220,124),(760,124)]), E([(620,212),(690,212),(690,148),(760,148)]),
  E([(220,272),(220,348),(760,348)]), E([(620,260),(690,260),(690,324),(760,324)])],
 starts=[(140,88)],
 labels=[("INVITE SENT",63,140,False)])

build("circuit-breaker-states", "Circuit breaker states",
 "State machine: a circuit breaker starts CLOSED, opens when the failure rate crosses the threshold, moves to HALF_OPEN after the wait duration, then returns to CLOSED if all test calls succeed or back to OPEN if any fails.",
 700, 440,
 [S("CLOSED",80,140,w=200,h=90), S("OPEN",420,140,True,w=200,h=90), S("HALF_OPEN",420,300,w=200,h=90)],
 [E([(180,98),(180,140)]), E([(280,185),(420,185)],accent=True), E([(480,230),(480,300)]), E([(560,300),(560,230)],dash=True),
  E([(420,345),(180,345),(180,230)])],
 starts=[(180,92)],
 labels=[("THRESHOLD HIT",310,164,True),("WAIT DONE",396,259,False),("ANY TEST FAILS",568,259,False),("ALL TESTS PASS",262,324,False)])
