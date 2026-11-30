"""English text version of the Ministry of Employment and Labor's reply (Nov 30, 2026) to our information
disclosure request, with every disclosed table. Reads the files in 'MINISTRY DATA ACQUIRED NOV 30/'.
  python3 data_requests/translate_ministry.py   -> data_requests/ministry_response_2026-11-30_EN.txt"""
import os
import re
import zipfile
import xml.etree.ElementTree as ET

import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F = os.path.join(ROOT, "MINISTRY DATA ACQUIRED NOV 30")
OUT = os.path.join(ROOT, "data_requests", "ministry_response_2026-11-30_EN.txt")

IND = {
    "총계": "Total", "1차 금속 제조업": "Basic metals (24)", "가구 내 고용활동": "Activities of households as employers",
    "가구 제조업": "Furniture (32)", "가사서비스(필리핀 시범운영)": "Domestic services (Philippines pilot)",
    "가죽, 가방 및 신발 제조업": "Leather, bags and footwear (15)", "개인 간병 및 유사 서비스업": "Personal care services",
    "개인 및 소비용품 수리업": "Repair of personal and household goods", "건물 건설업": "Building construction",
    "건물 및 산업설비 청소업": "Cleaning of buildings and industrial facilities", "건물설비 설치 공사업": "Building equipment installation",
    "건설 폐기물 수집, 운반업": "Construction waste collection and transport", "건설 폐기물 처리업": "Construction waste treatment",
    "건설용 석재 채굴 및 쇄석 생산업": "Quarrying of construction stone and crushed stone", "건설장비 운영업": "Construction equipment operation",
    "건축물 일반 청소업": "General cleaning of buildings", "고무 및 플라스틱제품 제조업": "Rubber and plastic products (22)",
    "고무제품 및 플라스틱제품 제조업": "Rubber and plastic products (22)", "과실류 도매업": "Wholesale of fruit",
    "그 외 기타 비금속광물 광업": "Other non-metallic mineral mining", "금속 및 비금속 원료 재생업": "Metal and non-metal materials recovery",
    "금속가공제품 제조업; 기계 및 가구 제외": "Fabricated metal products, except machinery and furniture (25)",
    "금속가공제품 제조업;기계 및 가구 제외": "Fabricated metal products, except machinery and furniture (25)",
    "금속류 원료 재생업": "Metal materials recovery", "금속류 해체 및 선별업": "Metal dismantling and sorting",
    "금속류 해체, 선별 및 원료 재생업": "Metal dismantling, sorting and materials recovery", "금속원료 재생업": "Metal materials recovery",
    "기계장비 및 관련 물품 도매업": "Wholesale of machinery and equipment", "기관 구내식당업": "Institutional cafeterias",
    "기반조성 및 시설물 축조관련 전문공사업": "Site preparation and structural specialty construction",
    "기타 간이 음식점업": "Other quick-service restaurants", "기타 기계 및 장비 제조업": "Other machinery and equipment (29)",
    "기타 산업용 농산물 도매업": "Wholesale of other industrial agricultural products",
    "기타 산업용 농산물 및 산동물 도매업": "Wholesale of other industrial agricultural products and live animals",
    "기타 상품 전문 소매업": "Other specialized retail", "기타 생활용품 소매업": "Retail of other household goods",
    "기타 신선식품 및 단순 가공식품 도매업": "Wholesale of other fresh and simply processed foods",
    "기타 운송장비 제조업": "Other transport equipment (31; ships listed separately from 2023)",
    "기타 일반 및 생활 숙박시설 운영업": "Other general and residential lodging",
    "기타 전문, 과학 및 기술 서비스업": "Other professional, scientific and technical services",
    "기타 제품 제조업": "Other manufacturing (33)", "냉장 및 냉동 창고업": "Refrigerated and frozen warehousing",
    "담배 제조업": "Tobacco products (12)", "도매 및 상품 중개업": "Wholesale trade and commodity brokerage",
    "모래 및 자갈 채취업": "Sand and gravel extraction", "모터사이클 수리업": "Motorcycle repair",
    "목재 및 나무제품 제조업; 가구 제외": "Wood and wood products, except furniture (16)",
    "목재 및 나무제품 제조업;가구제외": "Wood and wood products, except furniture (16)",
    "무점포 소매업": "Non-store retail", "물류 터미널 운영업": "Logistics terminal operation", "보건업": "Health services",
    "비금속 광물제품 제조업": "Non-metallic mineral products (23)", "비금속광물 광업; 연료용 제외": "Non-metallic mineral mining, except fuel",
    "비금속류 원료 재생업": "Non-metal materials recovery", "비금속류 해체 및 선별업": "Non-metal dismantling and sorting",
    "비금속류 해체, 선별 및 원료 재생업": "Non-metal dismantling, sorting and materials recovery",
    "사업시설 유지·관리 서비스업": "Facility maintenance services", "사업지원 서비스업": "Business support services",
    "사회복지 서비스업": "Social welfare services", "산업용 기계 및 장비 수리업": "Repair of industrial machinery and equipment (34)",
    "산업용 세탁업": "Industrial laundry", "생활용품 도매업": "Wholesale of household goods",
    "서적, 잡지 및 기타 인쇄물 출판업": "Publishing of books, magazines and other print (not manufacturing)",
    "석회석 및 점토광업": "Limestone and clay mining", "선박 및 보트 건조업": "Ships and boats (311)",
    "섬유제품 제조업; 의복제외": "Textiles, except apparel (13)", "소금 채취업": "Salt extraction",
    "소매업; 자동차 제외": "Retail trade, except motor vehicles", "숙박업": "Accommodation",
    "스포츠 및 오락관련 서비스업": "Sports and recreation services", "시설물 유지관리 공사업": "Facility maintenance construction",
    "시설물 축조 관련 전문공사업": "Structural specialty construction", "식료품 제조업": "Food products (10)",
    "실내건축 및 건축마무리 공사업": "Interior and building finishing construction", "양식 어업": "Aquaculture",
    "여관업": "Inns", "여행사 및 기타 여행보조 서비스업": "Travel agencies and related services", "연근해 어업": "Coastal and offshore fishing",
    "영상ㆍ오디오 기록물 제작 및 배급업": "Video and audio production and distribution", "외국식 음식점업": "Foreign-cuisine restaurants",
    "욕탕업": "Public baths", "육류 도매업": "Wholesale of meat", "육림업": "Silviculture", "육상 여객 운송업": "Land passenger transport",
    "육지동물 및 반려동물 도매업": "Wholesale of livestock and pets", "육지동물 및 애완동물 도매업": "Wholesale of livestock and pets",
    "음ㆍ식료품 및 담배 중개업": "Brokerage of food, beverages and tobacco", "음료 제조업": "Beverages (11)",
    "음식점 및 주점업": "Restaurants and bars", "음악 및 기타 오디오물 출판업": "Music and other audio publishing",
    "의료, 정밀, 광학기기 및 시계 제조업": "Medical, precision and optical instruments, watches (27)",
    "의료용 물질 및 의약품 제조업": "Pharmaceuticals and medicinal chemicals (21)",
    "의복, 의복 액세서리 및 모피제품 제조업": "Apparel, accessories and fur (14)", "의복, 의복액세서리 및 모피제품 제조업": "Apparel, accessories and fur (14)",
    "인쇄 및 기록매체 복제업": "Printing and reproduction of recorded media (18)", "임대업; 부동산 제외": "Rental, except real estate",
    "임업 관련 서비스업": "Forestry services", "자동차 및 트레일러 제조업": "Motor vehicles and trailers (30)",
    "자동차 신품 부품 제조업": "New motor vehicle parts (part of 30, listed separately)", "자동차 전문 수리업": "Specialized motor vehicle repair",
    "자동차 종합 수리업": "General motor vehicle repair", "작물 재배업": "Crop farming",
    "작물재배 및 축산 관련 서비스업": "Crop and livestock support services", "재생용 재료 수집 및 판매업": "Collection and sale of recyclable materials",
    "전기 및 통신 공사업": "Electrical and telecommunications construction", "전기장비 제조업": "Electrical equipment (28)",
    "전문직별 공사업": "Specialty trade construction",
    "전자부품, 컴퓨터, 영상, 음향 및 통신장비 제조업": "Electronic components, computers, audio-visual and communication equipment (26)",
    "제과점업": "Bakeries", "종합 건설업": "General construction", "지정 외 폐기물 수집, 운반업": "Non-designated waste collection and transport",
    "지정 외 폐기물 처리업": "Non-designated waste treatment", "지정 폐기물 수집, 운반업": "Designated waste collection and transport",
    "지정 폐기물 처리업": "Designated waste treatment", "창작, 예술 및 여가관련 서비스업": "Creative, arts and leisure services",
    "채소류, 서류 및 향신작물류 도매업": "Wholesale of vegetables, tubers and spice crops", "천일염 생산 및 암염 채취업": "Sea salt and rock salt production",
    "축산업": "Livestock farming", "코크스, 연탄 및 석유정제품 제조업": "Coke, briquettes and refined petroleum (19)",
    "택배업": "Parcel delivery", "토목 건설업": "Civil engineering construction", "펄프, 종이 및 종이제품 제조업": "Pulp, paper and paper products (17)",
    "폐기물 수집, 운반, 처리 및 원료 재생업": "Waste collection, treatment and materials recovery", "폐기물 처리업": "Waste treatment",
    "하수, 폐수 및 분뇨 처리업": "Sewage and wastewater treatment", "한식 면요리 전문점": "Korean noodle restaurants",
    "한식 육류요리 전문점": "Korean meat restaurants", "한식 음식점업": "Korean restaurants", "한식 일반 음식점업": "General Korean restaurants",
    "한식 해산물요리 전문점": "Korean seafood restaurants", "항공 및 육상 화물 취급업": "Air and land cargo handling",
    "해체, 선별 및 원료 재생업": "Dismantling, sorting and materials recovery", "협회 및 단체": "Associations and organizations",
    "호텔업": "Hotels", "화학물질 및 화학제품 제조업; 의약품 제외": "Chemicals and chemical products, except pharmaceuticals (20)",
    "화학물질 및 화학제품 제조업;의약품 제외": "Chemicals and chemical products, except pharmaceuticals (20)", "휴양콘도 운영업": "Resort condominiums",
}
REG = {"총계": "Total", "강원": "Gangwon", "경기": "Gyeonggi", "경남": "Gyeongnam", "경북": "Gyeongbuk", "대구": "Daegu", "대전": "Daejeon",
       "부산": "Busan", "서울": "Seoul", "세종": "Sejong", "울산": "Ulsan", "인천": "Incheon", "전남광주": "Jeonnam and Gwangju",
       "전북": "Jeonbuk", "제주": "Jeju", "충남": "Chungnam", "충북": "Chungbuk"}
SEC = {"총계": "Total", "제조업": "Manufacturing", "조선업": "Shipbuilding", "농축산업": "Agriculture and livestock", "어업": "Fishing",
       "건설업": "Construction", "서비스업": "Services", "임업": "Forestry", "광업": "Mining"}


def local(t):
    return t.split("}")[-1]


def hwpx_tables(path):
    """All tables in an .hwpx file as lists of rows (cell text)."""
    z = zipfile.ZipFile(path)
    tabs = []
    for n in sorted(n for n in z.namelist() if re.match(r"Contents/section\d+\.xml", n)):
        root = ET.fromstring(z.read(n))
        for tbl in root.iter():
            if local(tbl.tag) != "tbl":
                continue
            rows = []
            for tr in tbl:
                if local(tr.tag) != "tr":
                    continue
                rows.append(["".join(x.text or "" for x in tc.iter() if local(x.tag) == "t").strip()
                             for tc in tr if local(tc.tag) == "tc"])
            tabs.append(rows)
    return tabs


def fmt_table(header, rows, widths=None):
    cols = list(zip(*([header] + rows)))
    w = widths or [max(len(str(c)) for c in col) for col in cols]
    line = lambda r: "  ".join(str(c).rjust(w[i]) if i else str(c).ljust(w[i]) for i, c in enumerate(r))
    return "\n".join([line(header), "  ".join("-" * x for x in w)] + [line(r) for r in rows])


def region_table(rows, names):
    """rows from an hwpx region/sector table with a header row of years (two cells per year for applied/issued)."""
    out = []
    for r in rows:
        if r and r[0] in names:
            out.append([names[r[0]]] + r[1:])
    return out


L = []
w = L.append
w("REPLY OF THE MINISTRY OF EMPLOYMENT AND LABOR (MOEL) TO OUR INFORMATION DISCLOSURE REQUEST")
w("English translation, prepared by our team. The Korean originals are in the folder 'MINISTRY DATA ACQUIRED NOV 30'.")
w("Request number 18019736, filed on open.go.kr; reply received November 30, 2026.")
w("Translation notes: E-9 = the Employment Permit System (EPS) visa for non-professional foreign workers. 'Workplace' translates")
w("사업장 (an establishment registered for employment insurance). 'Does not exist' translates 부존재 (the Ministry does not hold")
w("the information). Numbers are copied exactly; nothing was recalculated in the tables below except where marked 'our sum'.")
w("")
w("=" * 110)
w("1. THE REPLY LETTER")
w("=" * 110)
w("""
Hello. We reply as follows to the information disclosure request (request number 18019736) you filed through the
information disclosure system.

Results of our review of the information you requested:

1. Number of workplaces covered by employment insurance, by bands of insured Korean workers (year-end, 2015-2025)
   - Confirmed to be information our agency does not hold or manage; does not exist under Article 11(5)(1) of the
     Official Information Disclosure Act.
2. Number of workplaces employing E-9 workers and number of E-9 workers
   - Not managed by the number of insured Korean workers; only the totals of E-9 workplaces and E-9 workers are disclosed.
3. Total allowed workers, total additional allowed workers, and the number of workplaces whose "E-9 workers / allowed
   workers" is below 50%, 50-90%, 90-100%, 100%, above 100%
   - Information our agency does not hold or manage; does not exist under Article 11(5)(1) of the Act.
4. By round: applicant workplaces and persons, allocated workplaces and persons, workplaces given waiting numbers and
   not allocated, employment permits issued, entrants
   - Not managed by the number of insured Korean workers; only the totals of permit applications, permits issued and
     entrants are disclosed.
5. By year and round: manufacturing quota, use of the flexible allocation, allocated persons, permits issued,
   allocation score
   - The quota is managed only by year, and use of the flexible allocation is not managed separately, so this is
     information our Ministry does not hold (does not exist).
   - However, we hold statistics on the manufacturing quota and new permits issued in manufacturing, and disclose them.
   - For the allocation score, we disclose the points table of the points system.
6. Criteria for allowed workers and additional allowances, points table, allocation plan by round, per-workplace limit
   on new permits, rules for workplaces above their allowed number
   - Disclosed: the criteria for allowed workers and additional allowances, the points table, and the rules for
     workplaces above their allowed number.
   - The allocation plan by round contains internal material such as the review of permit requirements and is not
     disclosed.
7. Number of new and closed workplaces, by whether they employ E-9 workers
   - Information our agency does not hold or manage; does not exist.
8. All workplaces at the end of 2019 by E-9 share (E-9 / (insured Koreans + E-9): 0%, 0-10%, 10-20%, 20-30%, 30-50%,
   50% and above), and the number that closed by the end of 2021 and of 2023
   - The number of workplaces employing E-9 workers in 2019 is disclosed; the rest is information our agency does not
     hold or manage (does not exist).
9. Number of workplaces by size at the end of the previous and the current year (size transition table), by E-9 status
   - Information our agency does not hold or manage; does not exist.
10. Number of workplaces by the share of insured workers in KSCO major groups 7, 8 and 9 (0%, 0-25%, 25-50%, 50-75%,
    75% and above)
   - Information our agency does not hold or manage; does not exist.
11. Results of the recruitment of Korean workers before an employment permit application: openings, applicants,
    Koreans hired
   - Information our agency does not hold or manage; does not exist.
12. Average monthly pay of insured Korean workers and E-9 workers
   - Information our agency does not hold or manage; does not exist.
13. E-9 re-employment, workplace changes, departures
   - Disclosed: E-9 re-employment and approved workplace changes.
   - Departures are information under the jurisdiction of the Ministry of Justice under the Immigration Act; our agency
     does not hold or manage them (does not exist).
14. Tables of items 2-4 by industry division (KSIC 2-digit), province, and whether the workplace is a root industry
   - Item 2 disclosed; item 3 does not exist at our agency; item 4 disclosed.

We hope this answer helps. For further explanation, please contact the Foreign Workforce Division (044-202-7154) or the
Employment Insurance Planning Division (044-202-7358).

Grounds for non-disclosure: interference with the fair performance of duties, etc.
Non-disclosed content: information on audits, supervision, inspection, examinations, regulation, tenders and
contracts, technology development or personnel management, or matters in a decision-making or internal review
process, where there is substantial reason to believe that disclosure would significantly hinder the fair performance
of duties or research and development.
""".strip("\n"))
w("")
w("=" * 110)
w("2. DISCLOSED DATA (file 공개자료, 'Disclosed data')")
w("=" * 110)
T = hwpx_tables(os.path.join(F, "공개자료★.hwpx"))
w("\n(1) Workplaces covered by employment insurance: does not exist.\n")
w("(2) E-9 workplaces and E-9 workers, 2015-2025 (all industries; year-end). Partly disclosed.")
rows = [[r[0].replace("년", ""), r[1], r[2]] for r in T[0] if r and r[0].endswith("년")]
w(fmt_table(["Year", "E-9 workplaces", "E-9 workers"], rows))
w("Note in the original: year-end number of workplaces employing E-9 workers and E-9 workers working there. Before 2019,\nE-9 workplaces were not tracked separately ('-').\n")
w("(3) Allowed workers and cap-use bands: does not exist.\n")
w("(4) New employment permits: applications, issued, entrants (all industries). Partly disclosed.")
rows = [[r[0].replace("년", ""), r[1], r[2], r[3]] for r in T[1] if r and r[0].endswith("년")]
w(fmt_table(["Year", "New permit applications (persons)", "New permits issued (persons)", "Entrants (persons)"], rows))
w("Note in the original: entrants are workers who entered in that year, regardless of when their permit was issued.\n")
w("(5) Manufacturing quota and new permits issued in manufacturing. Partly disclosed.")
rows = [[r[0].replace("년", ""), r[1], r[2]] for r in T[2] if r and r[0].endswith("년")]
fill = [[r[0], r[1], r[2], f"{int(r[2].replace(',', '')) / int(r[1].replace(',', '')):.0%}"] for r in rows]
w(fmt_table(["Year", "Manufacturing quota", "New permits issued, manufacturing", "Issued / quota (our calculation)"], fill))
w("""
Points table for allocation (summary of the disclosed text; the original lists the items in a compressed form):
  - 9 bonus items, for example: a dormitory certified as excellent (up to 10 points for up to 2 years), completion of
    employer training (5 points), and other items worth 5 points each.
  - 8 penalty items, for example: 1 point per violation of specified items (up to 10 points, for 1 year), and 5 points
    each for listed violations (for 1 year).
  - Tie-breaks among workplaces with equal scores: (1) higher share of long-serving foreign workers, (2) no penalty
    points, (3) bonus points for providing housing, (4) computer lottery.
  - Workplaces with no bonus or penalty points: industries with a higher labor shortage rate come first.
""".strip("\n"))
w("\n(6) Criteria for allowed workers, points table, rules for workplaces above their allowed number. Partly disclosed.")
w("  - Criteria for allowed workers and additional allowances: see Annex 1 (section 3 below).")
w("  - Points table: as in (5).")
w("  - Rule for workplaces above their allowed number (answer): a workplace above its allowed number cannot be issued an\n"
  "    employment permit when it applies. However, when a change in the cap criteria lowers the total allowed number from\n"
  "    the previous year and the workplace ends up above it, existing contracts may be kept, extended or renewed, and the\n"
  "    workers re-employed.")
w("\n(7) New and closed workplaces by E-9 status: does not exist.")
w("\n(8) E-9 workplaces in 2019: 54,180 (all industries). The rest does not exist.")
w("\n(9) Size transition table: does not exist.   (10) KSCO 7-9 shares: does not exist.")
w("(11) Korean recruitment before applying: does not exist.   (12) Monthly pay: does not exist.")
w("\n(13) E-9 re-employment and approved workplace changes (all industries). Partly disclosed.")
yt = [t for t in T if sum(1 for r in t if r and r[0].endswith("년")) >= 9]     # year tables, in document order
assert len(yt) == 5, [t[0] for t in yt]
re_rows = {r[0].replace("년", ""): r[1] for r in yt[3] if r and r[0].endswith("년")}      # 재고용인원, 2015-2025
ch_rows = {r[0].replace("년", ""): r[1] for r in yt[4] if r and r[0].endswith("년")}      # 사업장변경 승인, 2017-2025
assert re_rows["2015"] == "43,109" and ch_rows["2017"] == "55,434"
yrs = sorted(set(re_rows) | set(ch_rows))
w(fmt_table(["Year", "Re-employed E-9 workers", "Approved workplace changes"], [[y, re_rows.get(y, "-"), ch_rows.get(y, "-")] for y in yrs]))
w("Notes in the original: re-employment counts are extracted as of the end of December 2025 for each year and may change with\n"
  "the extraction date. Workplace changes before 2017 are not held. (The original labels the second table's column\n"
  "'re-employed', but its title is 'approved workplace changes'; we follow the title.)")
w("\n(14) Items 2-4 by industry, province and root industry: item 2 in Annexes 2-4, item 3 does not exist, item 4 in Annex 5.")

# ---- Annex 1: caps
w("")
w("=" * 110)
w("3. ANNEX 1. CAPS PER WORKPLACE (manufacturing)")
w("=" * 110)
w("""
Cap (고용한도 = maximum number of foreign workers a workplace may employ), by insured Korean workers:

  2015 to Sept 2022                      Sept 2022 to Sept 2023                          From Sept 2023
  1-5        5                           1-10     9 (insured Koreans + 5, at most 9)     1-10     insured Koreans + 10
  6-10       7                           11-50    15 (no more than insured Koreans)      11-50    30 (no more than 2 x insured Koreans)
  11-30      10                          51-100   17                                     51-100   35
  31-50      12                          101-150  20                                     101-150  40
  51-100     15                          151-200  25                                     151-200  50
  101-<150   20                          201-300  30                                     201-300  60
  151-200    25                          301+     40                                     301+     80
  201-300    30
  301+       40

Cap uplifts:
  (Industry) Workplaces in root industries (뿌리산업) and in the following industries get a 20% higher cap:
    2015 (12 industries): food (10), rubber and plastics (22), basic metals (24), fabricated metal (25), electronics (26),
      medical and precision instruments (27), electrical equipment (28), other machinery (29), motor vehicles (30),
      other transport equipment (31), furniture (32), other manufacturing (33)
    2016-2017 (5): food (10), rubber and plastics (22), fabricated metal (25), other machinery (29), other transport (31)
    2018 (6): food (10), rubber and plastics (22), fabricated metal (25), other machinery (29), motor vehicles (30),
      other transport (31)
    2019-2020 (5): food (10), textiles (13), rubber and plastics (22), fabricated metal (25), other machinery (29)
    2021 (6): food (10), textiles (13), rubber and plastics (22), fabricated metal (25), electronics (26), other machinery (29)
    2022 (7): food (10), textiles (13), rubber and plastics (22), fabricated metal (25), electronics (26), other machinery
      (29), ships and boats (311)
    2023 (7): food (10), textiles (13), rubber and plastics (22), fabricated metal (25), other machinery (29), furniture
      (32), ships and boats (311)
    2024 (7): food (10), textiles (13), chemicals (20), rubber and plastics (22), fabricated metal (25), other machinery
      (29), ships and boats (311)
    2025 (7): food (10), textiles (13), fabricated metal (25), other machinery (29), motor vehicles (30), other transport
      (31), ships and boats (311)
    2026 (7): food (10), textiles (13), wood (16), fabricated metal (25), other machinery (29), other transport (31),
      ships and boats (311)
  (Region) Workplaces in these areas get a higher cap:
    2015-2016, 20%: (1) outside Seoul, Incheon and Gyeonggi (Gangwon, Chungnam, Chungbuk, Jeonnam, Jeonbuk, Gyeongnam,
      Gyeongbuk, Jeju, Busan, Daegu, Gwangju, Daejeon, Ulsan, Sejong); (2) Gyeonggi cities and counties with fewer than
      200,000 people (Anseong, Guri, Uiwang, Pocheon, Yangpyeong, Yeoju, Hanam, Dongducheon, Gwacheon, Gapyeong,
      Yeoncheon); (3) remote areas in Seoul, Incheon and Gyeonggi under Article 7 of the Enforcement Rule of the Income
      Tax Act.
    2017: as above, without Hanam.
    2018-2019: as above, without Guri.
    2020-2024: as 2017, plus (3) the top 10% of Gyeonggi cities and counties by SME manufacturers per resident
      (Hwaseong, Siheung), plus remote areas.
    2025: as 2020-2024, with Hwaseong and Gimpo as the top 10%.
    2026: 30% outside Seoul, Incheon and Gyeonggi (the list in the original ends after Gyeongbuk); 20% for the Gyeonggi
      areas above (small cities and counties; Hwaseong and Gimpo; remote areas).
  Industry and region uplifts can be combined.

Limit on new permits per workplace (신규고용허가서 발급한도), by insured Korean workers:
  2015 to Sept 2022: 1-5: 3; up to 10: 3; 11-30: 4; 31-50: 4; 51-100: 5; 101-<150: 5; 151-200: 6; 201-300: 6; 301+: 6
    (the original merges cells; its band '4명 이상 10명 이하' overlaps '1명 이상 5명 이하' and is printed as is)
  Sept 2022 until applications in Q2 2023: 1-10: 4; 11-50: 5; 51-100: 6; 101-150: 6; 151-200: 7; 201-300: 7; 301+: 7
  The per-workplace limit on new permits was abolished by the Foreign Workforce Policy Committee decision (MOEL notice
  2022-584) and has not applied from the Q2 2023 application round.
""".strip("\n"))


# ---- Annex 2, 5, 6: region and sector tables
def year_header(rows):
    for r in rows:
        if any(re.match(r"20\d\d년", c) for c in r):
            return [c.replace("년", "") for c in r if re.match(r"20\d\d년", c)]
    return []


for fname, title in [("[붙임2] 지역별 외국인고용사업장 및 외국인 근무현황.hwpx", "4. ANNEX 2. FOREIGN-WORKER WORKPLACES AND FOREIGN WORKERS BY REGION"),
                     ("[붙임5] 고용허가 신청·접수 현황.hwpx", "5. ANNEX 5. EMPLOYMENT PERMIT APPLICATIONS AND ISSUANCE"),
                     ("[붙임6] 외국인력 입국현황.hwpx", "6. ANNEX 6. ENTRANTS OF FOREIGN WORKERS")]:
    w("")
    w("=" * 110)
    w(title)
    w("=" * 110)
    for rows in hwpx_tables(os.path.join(F, fname)):
        if len(rows) < 3:
            continue
        cap = rows[0][0]
        yrs = year_header(rows)
        two = any(r[:2] == ["신청", "발급"] for r in rows)
        names = SEC if any(r and r[0] in ("제조업", "농축산업") for r in rows) else REG
        body = region_table(rows, names)
        cap_en = (cap.replace("<지역별 외국인 고용사업장 현황>", "Workplaces employing E-9 workers, by region (year-end)")
                  .replace("<지역별 외국인력 근무현황>", "E-9 workers by region (year-end)")
                  .replace("<지역별 고용허가 신청·발급 건수>", "Employment permit applications and issuance, by region")
                  .replace("<업종별 고용허가 신청·발급 건수>", "Employment permit applications and issuance, by sector")
                  .replace("<지역별 외국인력 입국현황>", "E-9 entrants by region")
                  .replace("<업종별 외국인력 입국현황>", "E-9 entrants by sector")
                  .replace("(단위: 명)", "(persons)").replace("(단위: 개소)", "(workplaces)"))
        if "외국인 고용사업장" in cap:
            cap_en = cap_en.replace("(persons)", "(workplaces; the original says 'persons')")
        w("\n" + cap_en)
        hdr = ["Region" if names is REG else "Sector"] + ([f"{y} {k}" for y in yrs for k in ("applied", "issued")] if two else yrs)
        w(fmt_table(hdr, body))
        notes = [r[0] for r in rows if r and r[0].startswith("※")]
        for n in notes:
            n_en = (n.replace("※ 연도말 기준 외국인노동자(E-9)를 고용하고 있는 사업장 수 기준이며, 2019년 이전에는 E-9 고용사업장을 구분해 관리하지 않음",
                              "Note: year-end workplaces employing E-9 workers; E-9 workplaces were not tracked separately before 2019.")
                    .replace("※ 연도말 기준 사업장에 근로를 제공하고 있는 외국인노동자(E-9) 수 기준", "Note: year-end E-9 workers working at workplaces.")
                    .replace("※ ’20년 이전 고용허가 신청·접수 지역별 현황은 관리하고 있지 않음", "Note: applications by region before 2020 are not held.")
                    .replace("※ 고용허가서 발급일자와 무관하게 당해연도에 입국한 외국인력(E-9) 현황임", "Note: E-9 workers who entered in that year, regardless of permit issue date."))
            w(n_en)
        if two and names is SEC:
            w("Our remark: in this sector table the 'issued' column equals the 'applied' column for every sector in 2021-2025,\n"
              "while the totals differ (e.g. 2024: 92,370 applied, 78,645 issued). The sector-level 'issued' figures look\n"
              "copied from 'applied' and should not be used. The totals here also differ from table (4) in section 2\n"
              "(2024: 72,942 applied, 59,217 issued), which counts new permits only.")

# ---- Annex 3, 4: by industry
for fname, title, unit in [("[붙임3] 외국인(E-9) 고용사업장 중분류별 현황.xlsx", "7. ANNEX 3. WORKPLACES EMPLOYING E-9 WORKERS, BY INDUSTRY (year-end)", "workplaces"),
                           ("[붙임4] 외국인노동자(E-9) 중분류별 근무현황.xlsx", "8. ANNEX 4. E-9 WORKERS, BY INDUSTRY (year-end)", "workers")]:
    w("")
    w("=" * 110)
    w(title)
    w("=" * 110)
    x = pd.read_excel(os.path.join(F, fname), sheet_name=None, header=None)
    data, order = {}, []
    for sheet, v in x.items():
        y = sheet.replace("년", "")
        v = v.dropna(how="all")
        for _, r in v.iterrows():
            if pd.isna(r[0]):
                continue
            ko = str(r[0]).split("_", 1)[-1].strip()
            en = IND.get(ko, ko + " (untranslated)")
            if en not in order:
                order.append(en)
            data.setdefault(en, {})[y] = data.get(en, {}).get(y, 0) + (0 if pd.isna(r[1]) else int(r[1]))
    yrs = list(k.replace("년", "") for k in x.keys())
    rows = [[en] + [f"{data[en].get(y, 0):,}" if y in data[en] else "" for y in yrs] for en in order]
    w(f"Industry divisions as listed by the Ministry (KSIC revision 9 in 2015-16, 10 in 2017-23, 11 in 2024-25; rows with the\n"
      f"same name in different revisions are merged). Manufacturing divisions carry their KSIC code in parentheses.\nUnit: {unit}.")
    w(fmt_table(["Industry"] + yrs, rows))
    if unit == "workers":
        w("Note: in the original 2020 sheet the total row has no label; its value is 181,073, and the rows add up to it.")

w("")
w("=" * 110)
w("9. MANUFACTURING TOTALS (our sums of Annexes 3 and 4)")
w("=" * 110)
import json
J = json.load(open(os.path.join(ROOT, "data_requests", "ministry_response_2026-11-30.json")))
yrs = sorted(J["e9_workers_mfg"])
w("Manufacturing = KSIC section C: all manufacturing divisions above, including printing (18), repair of industrial\n"
  "machinery (34) and ships and boats (311, its own row from 2023). The rows add up to the totals every year, so there is\n"
  "no double counting.")
w(fmt_table(["Year", "E-9 workplaces, manufacturing", "E-9 workers, manufacturing"],
            [[y, f"{J['e9_workplaces_mfg'][y]:,}" if y in J["e9_workplaces_mfg"] else "-", f"{J['e9_workers_mfg'][y]:,}"] for y in yrs]))
open(OUT, "w").write("\n".join(L) + "\n")
print("wrote", OUT)
