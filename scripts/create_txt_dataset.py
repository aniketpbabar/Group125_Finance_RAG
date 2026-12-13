
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "dataset" / "text_files"
OUTPUT.mkdir(parents=True, exist_ok=True)

documents = {
    "01_RBI_Monetary_Policy.txt": """
DOCUMENT TITLE: RBI Monetary Policy Framework
DOCUMENT TYPE: Finance research note based on an official source
PUBLISHER: Reserve Bank of India (RBI)
SOURCE URL: https://www.rbi.org.in/Scripts/FS_Overview.aspx?fn=2752
SOURCE ACCESSED: 10 December 2026

1. INTRODUCTION

Monetary policy refers to the actions taken by a central bank to
influence monetary and financial conditions in an economy.
In India, the Reserve Bank of India is responsible for conducting
monetary policy under the RBI Act, 1934.

2. PRIMARY OBJECTIVE

The primary objective of India's monetary policy is to maintain
price stability while keeping in mind the objective of growth.

3. INFLATION TARGETING

India follows a flexible inflation targeting framework.
The inflation target is expressed in terms of the Consumer Price
Index (CPI).

The RBI source records the inflation target as 4 percent, with
a lower tolerance limit of 2 percent and an upper tolerance
limit of 6 percent for the period April 2026 to March 2031.

4. MONETARY POLICY COMMITTEE

The Monetary Policy Committee (MPC) is a six-member committee
constituted under Section 45ZB of the RBI Act.

The MPC determines the policy interest rate required to achieve
the inflation target.

5. POLICY REPO RATE AND TRANSMISSION

The policy repo rate is an important monetary policy instrument.
Changes in the policy rate influence money-market rates and
financial conditions.

These changes can affect bank lending and deposit rates,
borrowing costs, investment, consumption, aggregate demand,
inflation and economic growth.

6. LIQUIDITY MANAGEMENT

The RBI uses liquidity management operations to keep the
Weighted Average Call Rate (WACR) aligned with the policy
repo rate, supporting monetary policy transmission.

7. IMPORTANT TERMS

CPI: Consumer Price Index.
MPC: Monetary Policy Committee.
Repo Rate: Policy rate at which the RBI provides funds to
eligible banks against eligible collateral.
WACR: Weighted Average Call Rate.
Inflation Targeting: A monetary policy framework focused on
achieving a specified inflation target.

SOURCE NOTE:
This is a concise research summary prepared from the RBI
Monetary Policy Overview. It is not a verbatim RBI publication.
For current policy rates and decisions, consult the latest
RBI MPC resolution.
""",

    "02_SEBI_Investor_Protection.txt": """
DOCUMENT TITLE: Investor Protection and Investor Rights
DOCUMENT TYPE: Finance research note based on an official source
PUBLISHER: Securities and Exchange Board of India (SEBI)
SOURCE URL: https://investor.sebi.gov.in/Investor-charter.html
SOURCE ACCESSED: 10 December 2026

1. INTRODUCTION

The Securities and Exchange Board of India (SEBI) is the
securities-market regulator in India.

Investor protection is an important part of maintaining fair,
transparent and trustworthy securities markets.

2. INVESTOR CHARTER

SEBI has framed an Investor Charter to promote transparency,
investor awareness, trust and confidence.

The charter explains investor rights, responsibilities,
grievance redressal mechanisms and good practices.

3. IMPORTANT INVESTOR RIGHTS

Investors have the right to fair and equitable treatment.

Investors can expect grievance redressal within the applicable
time limits through the prescribed mechanisms.

Investors should receive quality services from SEBI-recognised
market infrastructure institutions and registered intermediaries.

Investors may use the applicable online dispute resolution
mechanisms for eligible disputes.

4. INVESTOR RESPONSIBILITIES

Investors should deal with SEBI-recognised market infrastructure
institutions and SEBI-registered intermediaries.

They should read and understand documents before investing.

They should understand investment risks, fees, charges and
other transaction-related costs.

They should maintain transaction records and account statements.

They should report discrepancies and grievances through
the appropriate channels within prescribed timelines.

5. INVESTOR SAFETY PRACTICES

Investors should never share passwords, login credentials,
or other critical account information.

They should verify the registration status of intermediaries.

They should avoid making investment decisions based only
on unsolicited tips or promises of guaranteed returns.

6. GRIEVANCE REDRESSAL

SEBI's SCORES platform provides an online mechanism for
investors to lodge and track eligible securities-market
grievances.

Official portal:
https://scores.gov.in/

7. IMPORTANT TERMS

SEBI: Securities and Exchange Board of India.
Investor Charter: Document explaining investor rights,
responsibilities and service standards.
SCORES: SEBI Complaints Redress System.
Intermediary: An entity providing regulated securities-market
services.

SOURCE NOTE:
This is a concise research summary based on SEBI's official
Investor Charter. It is not a verbatim SEBI publication.
""",

    "03_NSE_Equity_Market.txt": """
DOCUMENT TITLE: Indian Equity Market and Trading Mechanism
DOCUMENT TYPE: Finance research note based on official sources
PUBLISHER: National Stock Exchange of India (NSE)
SOURCE URL:
https://www.nseindia.com/static/products-services/about-equity-market

ADDITIONAL SOURCE:
https://betanseapi.nseindia.com/static/products-services/equity-market-segment

SOURCE ACCESSED: 10 December 2026

1. INTRODUCTION

The equity market is a financial market in which securities
representing ownership in companies are issued and traded.

The National Stock Exchange of India operates an equity
market segment that facilitates trading in listed securities.

2. EQUITY MARKET PARTICIPANTS

Important participants include:

Investors: Individuals or institutions buying and selling securities.
Listed Companies: Companies whose securities are admitted
to trading on an exchange.
Stock Brokers: Registered intermediaries that facilitate trades.
Clearing Corporations: Institutions responsible for clearing
and settlement processes.
Regulators: Authorities responsible for market regulation.

3. ELECTRONIC TRADING

NSE introduced fully automated screen-based trading.

Its trading system uses an order-driven market mechanism.
Buy and sell orders are matched according to applicable
price and time priority rules.

4. ORDER MATCHING

An order is matched when compatible buy and sell orders
meet the exchange's matching conditions.

Where orders have the same price, time priority can determine
which order is matched first.

5. ROLLING SETTLEMENT

In a rolling settlement system, each trading day is treated
as a separate trading period.

NSE's published market-segment information describes
T+1 settlement for its regular rolling settlement segment.
T represents the trade date and T+1 represents the next
working day, subject to applicable holidays.

Settlement cycles and eligibility can change under
exchange and regulatory rules.

6. MARKET INFORMATION

Equity-market information includes:

Listed securities.
Trading volumes.
Market turnover.
Market capitalisation.
Price movements.
Market indices.
Clearing and settlement information.

7. IMPORTANT TERMS

Equity Share: A security representing ownership in a company.
Stock Exchange: A regulated platform for securities trading.
Order-Driven Market: A market in which buy and sell orders
are matched according to defined rules.
Market Capitalisation: Market price per share multiplied
by the number of outstanding shares.
Rolling Settlement: Settlement based on individual trading days.
T+1: Settlement on the next working day after the trade date.

SOURCE NOTE:
This is a concise research summary based on NSE's published
equity-market and market-segment information. It is not a
verbatim NSE publication. Refer to current exchange circulars
for applicable trading and settlement rules.
""",

    "04_Financial_Inclusion.txt": """
DOCUMENT TITLE: Financial Inclusion in India
DOCUMENT TYPE: Finance research note based on official sources
PUBLISHER: Reserve Bank of India (RBI)
SOURCE URL:
https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=1307&UrlPage=

ADDITIONAL SOURCE:
https://www.rbi.org.in/Scripts/FS_Overview.aspx?fn=2754

SOURCE ACCESSED: 10 December 2026

1. INTRODUCTION

Financial inclusion refers to improving access to useful,
affordable and appropriate formal financial services.

It supports individuals, households and businesses in
accessing financial products and services.

2. FINANCIAL SERVICES

Financial inclusion covers access to services such as:

Bank accounts and savings facilities.
Credit and lending services.
Insurance products.
Pension services.
Digital payment facilities.
Financial education and literacy.

3. NATIONAL STRATEGY FOR FINANCIAL INCLUSION

The RBI's National Strategy for Financial Inclusion
(NSFI) 2025-30 provides a framework for improving
financial inclusion in India.

The strategy focuses on a coordinated approach involving
financial-sector stakeholders.

Its objectives include improving access to suitable,
affordable and responsible financial services and supporting
financial safety and security.

4. FINANCIAL LITERACY

Financial literacy helps individuals understand financial
products, services, risks and responsibilities.

Financial education can support informed decisions about
savings, borrowing, insurance and investments.

5. DIGITAL FINANCIAL INCLUSION

Digital financial services can improve access and convenience.

However, users should understand digital risks and follow
safe practices when using financial applications and
payment systems.

6. RESPONSIBLE CREDIT

Responsible borrowing requires understanding repayment
obligations, interest costs and household income.

Borrowers should avoid excessive indebtedness and should
not rely on fresh borrowing to repay existing loans without
understanding the resulting financial risks.

7. IMPORTANT TERMS

Financial Inclusion: Access to useful and affordable
formal financial services.
Financial Literacy: Knowledge and skills required to make
informed financial decisions.
Digital Payments: Electronic transfer of money.
Responsible Credit: Borrowing with an ability and plan
to repay obligations.
Financial Resilience: Ability to manage financial shocks
and maintain financial wellbeing.

SOURCE NOTE:
This is a concise research summary based on RBI's official
financial inclusion publications and overview. It is not a
verbatim RBI publication. The strategy period and policies
should be checked against the latest official RBI documents.
"""
}

for filename, content in documents.items():
    path = OUTPUT / filename
    path.write_text(content.strip() + "\n", encoding="utf-8")
    print("Created:", path)

print("\nTotal TXT documents created:", len(documents))
print("Output folder:", OUTPUT)
