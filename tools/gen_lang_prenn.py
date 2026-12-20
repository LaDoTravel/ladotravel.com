"""Bản tiếng Anh + tiếng Hàn của /blog/thac-prenn-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 20/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'thac-prenn-da-lat'
DATE = '2026-12-21'
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=Th%C3%A1c+Prenn+L%C3%A2m+%C4%90%E1%BB%93ng'
SRC = [
    'https://www.sggp.org.vn/doi-thay-o-khu-du-lich-thac-prenn-post875448.html',
    'https://travelbui.com/thac-prenn-da-lat/',
    'https://hoadalattravel.vn/tin-hoa-dalat-travel/ceo-nguyen-xuan-duc-khao-sat-tea-resort-prenn-dip-gio-to-hung-vuong-2026/',
    'https://vinwonders.com/en/wonderpedia/news/prenn-falls-dalat/',
    'https://mia.vn/cam-nang-du-lich/kham-pha-ve-dep-hung-vi-cua-thac-prenn-da-lat-1465',
]
VI = '../../../blog/%s/index.html'

# ---------------- ENGLISH ----------------
en_body = f'''<p class="contact">📞 Direct contact – <b>Prenn Falls tourist area</b>: <a href="tel:+84949753587">0949 753 587</a> <small>(from Google Maps, Dec 2026)</small></p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Address</td><td>Foot of Prenn Pass, beside Highway 20 (sites list: No. 20 Lien Khuong – Prenn road), Xuan Huong ward – Da Lat, Lam Dong province (old address: Ward 3, Da Lat city)</td></tr>
<tr><td>From the centre</td><td>About 10–12 km from Da Lat Market, roughly 20–30 minutes by road</td></tr>
<tr><td>Ticket (sightseeing package)</td><td>Reference 220,000 VND per person; higher on public holidays (sites updated April 2026 and October 2026 agree). Children's price: no official information yet</td></tr>
<tr><td>Opening hours</td><td>About 7:30 – 17:00 (no official information from the operator yet; one older site lists 9:00 – 17:00)</td></tr>
<tr><td>Time needed</td><td>1–2 hours for the falls and lake; half a day if you go up to Au Lac Temple and have lunch on site</td></tr>
<tr><td>Best season</td><td>Dry season (about November – March): clear skies, dry paths; in the rainy season the falls carry more water but afternoons are often wet</td></tr>
</tbody></table></div>
<p class="mapbtn"><a href="{MAPS}" target="_blank" rel="noopener">📍 Directions on Google Maps</a></p>
<p>LaDo Travel rates Prenn <strong>4/5 for nature</strong>: the falls, stream and pine forest are real, but the tourist area is heavily built up (paths, bridges, temple, resort) – it is not as wild as <a href="{VI % 'thac-pongour'}">Pongour Falls</a> (Vietnamese).</p>
<p class="tip">Prices here come from the Hoa Dalat Travel price list recorded on 26 April 2026 and the Travelbui page (edited 28 October 2026) – the two sources match. Many older sites still say 50,000 VND; that was the price before the tourist area changed investor. Check the price board at the counter before you buy.</p>

<h2 id="t2">What is there at Prenn Falls?</h2><ul>
<li><strong>The name:</strong> according to MIA.vn and VinWonders, the K'Ho people say "Prenn" comes from "Prenh" – a wild bitter eggplant that grows at the stream's source; another legend links the name to a woman who led villagers against invaders. The falls are also called Tien Sa Falls.</li>
<li><strong>The curtain of water and the lake:</strong> the falls are about 20 m wide and drop into a lake below; a path loops around the lake and there is a spot where you can walk behind the curtain of water. Sources disagree on the height (about 10 m per MIA.vn and SGGP newspaper, 30 m per VinWonders).</li>
<li><strong>Boat at the foot of the falls:</strong> about 35,000 VND, charged separately from the ticket (per Travelbui, Vinpearl).</li>
<li><strong>Au Lac Temple on Phoenix Mountain (Phuong Hoang):</strong> a temple complex on the hilltop, with a ticket package that includes an electric cart up to the temple. According to SGGP (October 2026), the tourist area has paved the road and runs electric carts up to the upper temple.</li>
<li><strong>The new resort (Tea Resort Prenn):</strong> per SGGP, the new investor has added a swimming pool, a water park, an 85-room lodging area, a conference hall and a "Vietnamese tea" space. This part is man-made – if you only want the falls, focus on the lake and stream area.</li>
<li><strong>Older attractions may have changed:</strong> many articles from before 2024 mention a zoo, an orchid garden, a short cable car and jeeps up the hill. 2026 sources do not confirm these are still running – don't rely on old articles, ask at the counter.</li>
</ul>

<h2 id="t3">Ticket prices 2026 (reference)</h2><div class="tblwrap"><table><thead><tr><th>Package</th><th>Weekdays</th><th>Public holidays (approx.)</th></tr></thead><tbody>
<tr><td>Sightseeing (falls, lake)</td><td>220,000 VND</td><td>255,000 VND</td></tr>
<tr><td>Sightseeing + electric cart to Au Lac Temple</td><td>270,000 VND</td><td>299,000 VND</td></tr>
<tr><td>Sightseeing + lunch</td><td>440,000 VND</td><td>490,000 VND</td></tr>
<tr><td>All-in (electric cart + lunch)</td><td>490,000 VND</td><td>560,000 VND</td></tr>
<tr><td>Boat at the foot of the falls</td><td colspan="2">about 35,000 VND, charged separately</td></tr>
</tbody></table></div>
<ul>
<li><strong>Price source:</strong> the table follows Travelbui (edited 28 October 2026). Hoa Dalat Travel (26 April 2026) lists a "Prenn 1" package at 220,000 VND, higher packages at 440,000 – 990,000 VND and a 20% holiday surcharge – package names and contents may vary over time.</li>
<li><strong>Children:</strong> there is no official children's price list yet; sites only say it depends on height or age – ask at the counter.</li>
<li><strong>Buy at the official counter</strong> at the gate, not from touts on the road.</li>
</ul>

<h2 id="t4">Opening hours, when to go</h2><ul>
<li><strong>Hours:</strong> most 2025–2026 sites say about 7:30 – 17:00 daily (Vinpearl says 9:00 – 17:00). There is no official information yet – call ahead if you arrive close to closing time.</li>
<li><strong>Mornings:</strong> sunlight falls on the curtain of water, photos look better and it is quieter before tour groups arrive.</li>
<li><strong>Dry season (about November – March):</strong> VinWonders recommends this season – clear skies, dry stone steps; it is also the busiest season. For December and Tet 2027, see <a href="{VI % 'da-lat-thang-12'}">Da Lat in December</a> (Vietnamese).</li>
<li><strong>Rainy season (about April – October):</strong> the falls are stronger and there are fewer visitors; go in the morning because afternoons are often rainy.</li>
</ul>

<h2 id="t5">Getting there</h2><ul>
<li><strong>From the centre:</strong> take 3 Thang 4 street to Prenn Pass (Highway 20, towards Lien Khuong), go all the way down the pass and the gate is at the bottom, about 10–12 km. You pass the Datanla Falls gate on the way.</li>
<li><strong>Scooter:</strong> the most convenient. Prenn Pass is busy with trucks and coaches – ride slowly and stay in lane; see <a href="../di-deo-doc-da-lat-an-toan/index.html">riding Da Lat's mountain passes safely</a> and <a href="../thue-xe-may-da-lat/index.html">motorbike rental in Da Lat</a>.</li>
<li><strong>Taxi, ride-hailing:</strong> about 20–30 minutes from the centre. See <a href="../taxi-da-lat/index.html">taxis in Da Lat</a>.</li>
<li><strong>On your way in or out of Da Lat:</strong> Prenn is right on Highway 20 between Lien Khuong Airport and Da Lat, so it is easy to stop when you arrive or after checking out. See <a href="../san-bay-lien-khuong-ve-da-lat/index.html">Lien Khuong Airport to Da Lat</a>.</li>
<li><strong>Tours:</strong> some one-day Da Lat tours combine the falls on Prenn Pass – see <a href="../tour-da-lat-1-ngay/index.html">one-day Da Lat tours</a>.</li>
</ul>

<h2 id="t6">Tips</h2><ul>
<li><strong>Don't swim or paddle up close to the falls,</strong> and don't climb rocks off the path; the rocks around the falls are wet and mossy all year.</li>
<li><strong>Walking behind the water:</strong> bring a thin raincoat, a phone pouch and shoes with good grip.</li>
<li><strong>Au Lac Temple</strong> is a place of worship – dress modestly, keep your voice down, don't climb on the statues.</li>
<li><strong>Older people and small children</strong> should take the package with the electric cart rather than walking up the slope.</li>
<li><strong>Take your rubbish with you,</strong> and don't carve names into trees or rocks.</li>
</ul>

<h2 id="t7">Nearby</h2><ul>
<li><strong>Datanla Falls</strong> – about 5 km towards the centre, on the same Prenn Pass (per VinWonders); alpine coaster, zipline. See <a href="../thac-datanla-da-lat/index.html">Datanla Falls</a>.</li>
<li><strong>Tuyen Lam Lake</strong> – about 8.4 km (per VinWonders); turn off Prenn Pass. See <a href="../ho-tuyen-lam-da-lat/index.html">Tuyen Lam Lake</a>.</li>
<li><strong>Truc Lam Monastery – Robin Hill cable car</strong> – next to Tuyen Lam Lake, about 2–3 km from Datanla. See <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">Da Lat cable car – Truc Lam Monastery</a>.</li>
<li><strong>Pongour Falls</strong> – further south along Highway 20, about 45–50 km from central Da Lat; a good combination if you are heading towards Lien Khuong. See <a href="{VI % 'thac-pongour'}">Pongour Falls</a> (Vietnamese).</li>
</ul>
'''

en_faq = [
    ('Where is Prenn Falls, and which ward is it in?', 'The falls are at the foot of Prenn Pass, beside Highway 20 towards Lien Khuong, now in Xuan Huong ward – Da Lat, Lam Dong province (old address: Ward 3, Da Lat city), about 10–12 km from the centre.'),
    ('How much is the Prenn Falls ticket in 2026?', 'According to sites updated in April and October 2026, the sightseeing package is about 220,000 VND per person, more on public holidays; the package with an electric cart to the temple is about 270,000 VND and with lunch about 440,000 VND. These are reference prices.'),
    ('Why do many sites say the Prenn Falls ticket is 50,000 VND?', 'That is the old price, before the tourist area was redeveloped as Tea Resort Prenn. 2026 sources all list about 220,000 VND for the sightseeing package.'),
    ('What are the opening hours of Prenn Falls?', 'Most 2025–2026 sites say about 7:30 – 17:00 daily. There is no official information from the operator yet.'),
    ('Should I visit Prenn Falls or Datanla Falls?', 'Datanla is closer to the centre, its gate ticket is cheaper and it has more rides (alpine coaster, zipline). Prenn costs more and suits people who like the lake, the curtain of water and Au Lac Temple; it is an easy stop on the way up from Lien Khuong Airport.'),
    ('How long does a visit to Prenn Falls take?', 'About 1–2 hours for the falls and lake; half a day if you go up to Au Lac Temple and have lunch on site.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'What is there'), ('t3', 'Ticket prices 2026'), ('t4', 'Opening hours, when to go'),
          ('t5', 'Getting there'), ('t6', 'Tips'), ('t7', 'Nearby')]
en_more = [('thac-da-lat', 'Da Lat waterfalls: Datanla, Prenn, Pongour'), ('thac-datanla-da-lat', 'Datanla Falls, Da Lat'),
           ('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake, Da Lat'), ('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat'),
           ('da-lat-co-gi-choi', 'Things to do in Da Lat')]
en_src = list(zip(SRC, [
    'SGGP newspaper – Changes at the Prenn Falls tourist area (8 Oct 2026: Xuan Huong ward, Tea Resort Prenn, electric carts to the temple, new facilities; Vietnamese)',
    'Travelbui – Prenn Falls, Da Lat: current ticket prices (edited 28 Oct 2026: package prices, hours, boat; Vietnamese)',
    'Hoa Dalat Travel – Tea Resort Prenn survey (price list recorded 26 Apr 2026; Vietnamese)',
    'VinWonders – Prenn Falls (the name, distances to Datanla and Tuyen Lam Lake, dry season)',
    'MIA.vn – Prenn Falls, Da Lat (the name, size of the falls; old 2023 price list; Vietnamese)']))

make('en', SLUG, DATE,
     'Prenn Falls, Da Lat: 2026 ticket prices, hours, how to get there | LaDo',
     'Prenn Falls, Da Lat – 2026 ticket prices, opening hours, Au Lac Temple and tips',
     'Prenn Falls at the foot of Prenn Pass, Xuan Huong ward, about 10–12 km from central Da Lat: 2026 ticket packages (sightseeing, electric cart to Au Lac Temple, lunch), opening hours, what to see, best season, tips and nearby sights.',
     '<strong>Prenn Falls</strong> is Da Lat\'s "gateway" waterfall: it sits at the foot of Prenn Pass, right beside Highway 20 towards Lien Khuong, now in <strong>Xuan Huong ward – Da Lat, Lam Dong province</strong> (old address: Ward 3, Da Lat city), about 10–12 km from the centre. The falls are inside a tourist area now called <strong>Tea Resort Prenn</strong>, with a curtain of water pouring into a lake, a suspension bridge and the Au Lac Temple complex on Phoenix Mountain. This guide covers Prenn in depth; to compare it with Datanla and Pongour, see <a href="../thac-da-lat/index.html">Da Lat\'s best waterfalls</a>.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Nature', 'The gateway waterfall at the foot of Prenn Pass: 2026 ticket packages, electric cart to Au Lac Temple, hours, tips and nearby sights.'))

# ---------------- KOREAN ----------------
ko_body = f'''<p class="contact">📞 직접 문의 – <b>쁘렌 폭포 관광지 (KDL thác Prenn)</b>: <a href="tel:+84949753587">0949 753 587</a> <small>(구글 지도 기준, 2026년 12월)</small></p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody>
<tr><td>주소</td><td>쁘렌 고개(đèo Prenn) 아래, 20번 국도 옆 (사이트 표기: 리엔크엉 – 쁘렌 도로 20번지), 쑤언흐엉 동(phường Xuân Hương) – 달랏, 람동성 (구 주소: 달랏시 3동)</td></tr>
<tr><td>시내에서</td><td>달랏 시장에서 약 10–12km, 차로 약 20–30분</td></tr>
<tr><td>입장권 (관람 패키지)</td><td>1인 약 220,000동, 공휴일에는 더 비쌈 (2026년 4월·10월 업데이트 사이트가 동일). 어린이 요금: 공식 정보 없음</td></tr>
<tr><td>운영 시간</td><td>약 7:30 – 17:00 (관리 측의 공식 정보 없음, 오래된 한 사이트는 9:00 – 17:00로 표기)</td></tr>
<tr><td>소요 시간</td><td>폭포와 호수 1–2시간, 어우락 사원까지 오르고 안에서 점심을 먹으면 반나절</td></tr>
<tr><td>좋은 시기</td><td>건기 (약 11–3월) 하늘이 맑고 길이 마름. 우기에는 수량이 많지만 오후에 비가 잦음</td></tr>
</tbody></table></div>
<p class="mapbtn"><a href="{MAPS}" target="_blank" rel="noopener">📍 구글 지도 길찾기</a></p>
<p>LaDo Travel은 쁘렌 폭포의 <strong>자연 점수를 5점 만점에 4점</strong>으로 봅니다. 폭포, 개울, 소나무 숲은 진짜 자연이지만 관광지 안에 시설(산책로, 다리, 사원, 리조트)이 많아 <a href="{VI % 'thac-pongour'}">퐁가우 폭포(thác Pongour)</a>(베트남어)만큼 원시적이지는 않습니다.</p>
<p class="tip">요금은 Hoa Dalat Travel이 2026년 4월 26일 기록한 요금표와 Travelbui 페이지(2026년 10월 28일 수정)를 기준으로 했으며 두 자료가 일치합니다. 오래된 사이트에는 아직 50,000동으로 나오는데, 관광지 투자사가 바뀌기 전 요금입니다. 구매 전 매표소 요금표를 확인하세요.</p>

<h2 id="t2">쁘렌 폭포에는 무엇이 있나요?</h2><ul>
<li><strong>이름의 유래:</strong> MIA.vn과 VinWonders에 따르면 꺼호(K'Ho)족은 "쁘렌"이 개울 상류에 자라는 야생 쓴가지 "쁘렌(Prenh)"에서 왔다고 전합니다. 마을 사람들을 이끌고 외적과 싸운 여인과 관련된 전설도 있습니다. 띠엔사 폭포(thác Tiên Sa)라고도 부릅니다.</li>
<li><strong>물줄기와 호수:</strong> 폭포 폭은 약 20m이며 아래 호수로 떨어집니다. 호수를 도는 산책로와 물줄기 뒤로 들어가 볼 수 있는 곳이 있습니다. 높이는 자료마다 다릅니다 (MIA.vn과 SGGP 신문은 약 10m, VinWonders는 30m).</li>
<li><strong>폭포 아래 보트:</strong> 약 35,000동, 입장권과 별도 (Travelbui, Vinpearl 기준).</li>
<li><strong>프엉호앙 산(núi Phượng Hoàng)의 어우락 사원(đền Âu Lạc):</strong> 언덕 위의 사원 단지로, 사원까지 가는 전동카트가 포함된 패키지가 있습니다. SGGP(2026년 10월)에 따르면 관광지가 길을 포장하고 위쪽 사원까지 전동카트를 운행합니다.</li>
<li><strong>새 리조트 (Tea Resort Prenn):</strong> SGGP에 따르면 새 투자사가 수영장, 워터파크, 85실 숙박 시설, 컨퍼런스홀, "베트남 차" 공간을 새로 지었습니다. 인공 시설이므로 폭포 풍경만 원한다면 호수와 개울 쪽에 집중하세요.</li>
<li><strong>예전 시설은 바뀌었을 수 있음:</strong> 2024년 이전 글에는 동물원, 난초 정원, 짧은 케이블카, 언덕을 오르는 지프가 나오지만 2026년 자료에서는 운영 여부가 확인되지 않습니다. 오래된 글을 믿지 말고 매표소에 물어보세요.</li>
</ul>

<h2 id="t3">2026년 요금 (참고)</h2><div class="tblwrap"><table><thead><tr><th>패키지</th><th>평일</th><th>공휴일 (약)</th></tr></thead><tbody>
<tr><td>관람 (폭포, 호수)</td><td>220,000동</td><td>255,000동</td></tr>
<tr><td>관람 + 어우락 사원 전동카트</td><td>270,000동</td><td>299,000동</td></tr>
<tr><td>관람 + 점심</td><td>440,000동</td><td>490,000동</td></tr>
<tr><td>올인원 (전동카트 + 점심)</td><td>490,000동</td><td>560,000동</td></tr>
<tr><td>폭포 아래 보트</td><td colspan="2">약 35,000동, 별도</td></tr>
</tbody></table></div>
<ul>
<li><strong>요금 출처:</strong> 위 표는 Travelbui(2026년 10월 28일 수정) 기준입니다. Hoa Dalat Travel(2026년 4월 26일)은 "Prenn 1" 패키지 220,000동, 상위 패키지 440,000 – 990,000동, 공휴일 20% 할증으로 기록했습니다. 패키지 이름과 구성은 시기에 따라 다를 수 있습니다.</li>
<li><strong>어린이:</strong> 공식 어린이 요금표는 아직 없으며, 키나 나이에 따라 받는다고만 나옵니다. 매표소에 물어보세요.</li>
<li><strong>입구의 공식 매표소에서 구매</strong>하고, 길가에서 호객하는 사람에게 사지 마세요.</li>
</ul>

<h2 id="t4">운영 시간과 좋은 시기</h2><ul>
<li><strong>시간:</strong> 2025–2026년 사이트 대부분이 매일 약 7:30 – 17:00로 표기합니다 (Vinpearl은 9:00 – 17:00). 공식 정보가 없으니 마감 직전에 간다면 미리 전화하세요.</li>
<li><strong>오전:</strong> 햇빛이 물줄기를 비춰 사진이 예쁘고, 단체 관광객이 오기 전이라 한산합니다.</li>
<li><strong>건기 (약 11–3월):</strong> VinWonders가 추천하는 시기로 하늘이 맑고 돌계단이 말라 있습니다. 관광객이 가장 많은 시기이기도 합니다. 12월과 2027년 뗏(설)은 <a href="{VI % 'da-lat-thang-12'}">12월의 달랏</a>(베트남어)을 참고하세요.</li>
<li><strong>우기 (약 4–10월):</strong> 폭포 수량이 많고 관광객이 적습니다. 오후에 비가 잦으니 오전에 가세요.</li>
</ul>

<h2 id="t5">가는 방법</h2><ul>
<li><strong>시내에서:</strong> 3월 4일 거리(đường 3 Tháng 4)를 따라 쁘렌 고개(20번 국도, 리엔크엉 방향)로 가서 고개를 끝까지 내려가면 관광지 입구가 나옵니다. 약 10–12km이며 가는 길에 다딴라 폭포 입구를 지납니다.</li>
<li><strong>오토바이:</strong> 가장 편리합니다. 쁘렌 고개는 트럭과 버스가 많으니 천천히, 차선을 지켜 달리세요. <a href="../di-deo-doc-da-lat-an-toan/index.html">달랏 고갯길 안전 운전</a>, <a href="../thue-xe-may-da-lat/index.html">달랏 오토바이 대여</a>를 참고하세요.</li>
<li><strong>택시·차량 호출:</strong> 시내에서 약 20–30분. <a href="../taxi-da-lat/index.html">달랏 택시</a>를 참고하세요.</li>
<li><strong>달랏을 오가는 길에:</strong> 쁘렌은 리엔크엉 공항과 달랏을 잇는 20번 국도 바로 옆이라 도착할 때나 체크아웃 후에 들르기 쉽습니다. <a href="../san-bay-lien-khuong-ve-da-lat/index.html">리엔크엉 공항에서 달랏 가기</a>를 참고하세요.</li>
<li><strong>투어:</strong> 일부 달랏 1일 투어가 쁘렌 고개의 폭포들을 묶어 갑니다. <a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어</a>를 참고하세요.</li>
</ul>

<h2 id="t6">주의 사항</h2><ul>
<li><strong>수영하거나 물줄기 가까이 헤엄쳐 가지 말고,</strong> 산책로 밖 바위에 오르지 마세요. 폭포 주변 바위는 일 년 내내 젖어 있고 이끼가 껴 있습니다.</li>
<li><strong>물줄기 뒤로 들어갈 때:</strong> 얇은 우비, 휴대폰 방수팩, 미끄럼 방지 신발을 준비하세요.</li>
<li><strong>어우락 사원</strong>은 예배 장소입니다. 단정한 옷차림, 작은 목소리, 조각상에 오르지 않기.</li>
<li><strong>어르신과 어린이</strong>는 비탈길을 걷기보다 전동카트 포함 패키지를 고르세요.</li>
<li><strong>쓰레기는 가져가고,</strong> 나무나 바위에 이름을 새기지 마세요.</li>
</ul>

<h2 id="t7">함께 가기 좋은 곳</h2><ul>
<li><strong>다딴라 폭포(thác Datanla)</strong> – 시내 방향으로 약 5km, 같은 쁘렌 고개 (VinWonders 기준). 알파인 코스터, 짚라인. <a href="../thac-datanla-da-lat/index.html">다딴라 폭포</a> 참고.</li>
<li><strong>뚜옌럼 호수(hồ Tuyền Lâm)</strong> – 약 8.4km (VinWonders 기준), 쁘렌 고개에서 갈라져 들어갑니다. <a href="../ho-tuyen-lam-da-lat/index.html">뚜옌럼 호수</a> 참고.</li>
<li><strong>쭉람 선원 – 로빈 언덕 케이블카</strong> – 뚜옌럼 호수 옆, 다딴라에서 약 2–3km. <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">달랏 케이블카 – 쭉람 선원</a> 참고.</li>
<li><strong>퐁가우 폭포(thác Pongour)</strong> – 20번 국도를 따라 더 남쪽, 달랏 시내에서 약 45–50km. 리엔크엉 방향으로 갈 때 묶기 좋습니다. <a href="{VI % 'thac-pongour'}">퐁가우 폭포</a>(베트남어) 참고.</li>
</ul>
'''

ko_faq = [
    ('쁘렌 폭포는 어디에 있고 어느 동에 속하나요?', '쁘렌 고개 아래, 리엔크엉 방향 20번 국도 옆에 있으며 현재 람동성 달랏 쑤언흐엉 동(phường Xuân Hương)에 속합니다 (구 주소: 달랏시 3동). 시내에서 약 10–12km입니다.'),
    ('2026년 쁘렌 폭포 입장료는 얼마인가요?', '2026년 4월·10월 업데이트 사이트에 따르면 관람 패키지가 1인 약 220,000동이며 공휴일에는 더 비쌉니다. 사원 전동카트 포함 패키지는 약 270,000동, 점심 포함은 약 440,000동입니다. 참고 요금입니다.'),
    ('왜 많은 사이트에 쁘렌 폭포 입장료가 50,000동으로 나오나요?', '관광지가 Tea Resort Prenn으로 재개발되기 전의 옛 요금입니다. 2026년 자료는 모두 관람 패키지를 약 220,000동으로 표기합니다.'),
    ('쁘렌 폭포 운영 시간은 어떻게 되나요?', '2025–2026년 사이트 대부분이 매일 약 7:30 – 17:00로 표기합니다. 관리 측의 공식 정보는 아직 없습니다.'),
    ('쁘렌 폭포와 다딴라 폭포 중 어디가 좋나요?', '다딴라는 시내에서 더 가깝고 입장료가 싸며 놀이 시설(알파인 코스터, 짚라인)이 많습니다. 쁘렌은 더 비싸지만 호수, 물줄기, 어우락 사원 풍경을 좋아하는 사람에게 맞고, 리엔크엉 공항에서 올라오는 길에 들르기 편합니다.'),
    ('쁘렌 폭포 관람은 얼마나 걸리나요?', '폭포와 호수는 약 1–2시간, 어우락 사원에 오르고 안에서 점심을 먹으면 반나절입니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '무엇이 있나요'), ('t3', '2026년 요금'), ('t4', '운영 시간과 시기'),
          ('t5', '가는 방법'), ('t6', '주의 사항'), ('t7', '함께 가기 좋은 곳')]
ko_more = [('thac-da-lat', '달랏 폭포 총정리'), ('thac-datanla-da-lat', '달랏 다딴라 폭포'),
           ('ho-tuyen-lam-da-lat', '달랏 뚜옌럼 호수'), ('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기'),
           ('da-lat-co-gi-choi', '달랏 가볼 만한 곳')]
ko_src = list(zip(SRC, [
    'SGGP 신문 – 쁘렌 폭포 관광지의 변화 (2026년 10월 8일: 쑤언흐엉 동, Tea Resort Prenn, 사원 전동카트, 신규 시설, 베트남어)',
    'Travelbui – 달랏 쁘렌 폭포 현재 요금 (2026년 10월 28일 수정: 패키지 요금, 운영 시간, 보트, 베트남어)',
    'Hoa Dalat Travel – Tea Resort Prenn 답사 (2026년 4월 26일 요금표, 베트남어)',
    'VinWonders – Prenn Falls (이름의 유래, 다딴라·뚜옌럼 호수까지 거리, 건기)',
    'MIA.vn – 달랏 쁘렌 폭포 (이름의 유래, 폭포 크기, 2023년 옛 요금표, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 쁘렌 폭포: 2026년 입장료, 운영 시간, 가는 방법 | LaDo',
     '달랏 쁘렌 폭포(Prenn) – 2026년 입장료, 운영 시간, 어우락 사원과 여행 팁',
     '쁘렌 고개 아래 쑤언흐엉 동, 달랏 시내에서 약 10–12km인 쁘렌 폭포: 2026년 패키지 요금(관람, 어우락 사원 전동카트, 점심), 운영 시간, 볼거리, 좋은 시기, 주의 사항과 주변 명소.',
     '<strong>쁘렌 폭포(thác Prenn)</strong>는 달랏의 "관문" 폭포입니다. 리엔크엉 방향 20번 국도 바로 옆, 쁘렌 고개 아래에 있으며 현재 <strong>람동성 달랏 쑤언흐엉 동(phường Xuân Hương)</strong>에 속하고 (구 주소: 달랏시 3동) 시내에서 약 10–12km 떨어져 있습니다. 폭포는 현재 <strong>Tea Resort Prenn</strong>이라는 이름의 관광지 안에 있으며, 호수로 떨어지는 물줄기, 흔들다리, 프엉호앙 산 위의 어우락 사원 단지가 있습니다. 이 글은 쁘렌만 자세히 다룹니다. 다딴라, 퐁가우와 비교하려면 <a href="../thac-da-lat/index.html">달랏 폭포 총정리</a>를 보세요.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('명소', '쁘렌 고개 아래 관문 폭포: 2026년 패키지 요금, 어우락 사원 전동카트, 운영 시간, 주의 사항과 주변 명소.'))
