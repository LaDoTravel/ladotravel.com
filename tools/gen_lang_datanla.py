"""Bản tiếng Anh + tiếng Hàn của /blog/thac-datanla-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng, cập nhật 20/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'thac-datanla-da-lat'
DATE = '2026-12-21'
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=Khu+du+l%E1%BB%8Bch+th%C3%A1c+Datanla+L%C3%A2m+%C4%90%E1%BB%93ng'
SRC = [
    'https://merperle.vn/vi/properties/merperle-dalat-hotel/articles/thac-datanla-da-lat',
    'https://hoadalattravel.vn/dia-diem-du-lich/thac-datanla-da-lat/',
    'https://vinwonders.com/en/wonderpedia/news/datanla-waterfalls-dalat/',
    'https://mia.vn/cam-nang-du-lich/kham-pha-su-hap-dan-ben-trong-thac-datanla-giua-long-da-lat-mong-mo-1367',
]
VI = '../../../blog/%s/index.html'

# ---------------- ENGLISH ----------------
en_body = f'''<p class="contact">📞 Direct contact – <b>Datanla Falls tourist area</b>: <a href="tel:+84981166068">0981 166 068</a> · <a href="https://dalattourist.com.vn/" target="_blank" rel="noopener">dalattourist.com.vn</a> <small>(from Google Maps, Dec 2026)</small></p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Address</td><td>Highway 20, Prenn Pass, Xuan Huong ward – Da Lat, Lam Dong province (old address: Ward 3, Da Lat city)</td></tr>
<tr><td>From the centre</td><td>About 5 km from Da Lat Market, roughly 15 minutes by scooter or taxi</td></tr>
<tr><td>Gate ticket (Fall 1)</td><td>Reference 80,000 VND adults, 50,000 VND children (sites updated Oct–Dec 2026; older sites list 50,000/25,000)</td></tr>
<tr><td>Fall 1 coaster</td><td>Reference 110,000 VND one way, 130,000 VND return for adults; 90,000 VND return for children</td></tr>
<tr><td>Fall 3 coaster</td><td>Reference 250,000 VND adults, 150,000 VND children (return, includes a visit to Fall 3)</td></tr>
<tr><td>Opening hours</td><td>About 7:15/7:30 – 17:00; gate tickets stop selling after about 16:30 (no official confirmation from the operator yet)</td></tr>
<tr><td>Time needed</td><td>1.5–2 hours for Fall 1 and the coaster; half a day if you add Fall 3 or the zipline</td></tr>
<tr><td>Best season</td><td>Dry season (about November – April): dry paths, clear skies. Rainy season (May – October): more water in the falls, but slippery</td></tr>
</tbody></table></div>
<p><a href="{MAPS}" target="_blank" rel="noopener">📍 Directions on Google Maps</a></p>
<p>LaDo Travel rates Datanla <strong>4/5 for nature</strong>: the falls and pine forest are real, but the tourist area has added many steps, coaster tracks and service stalls – it is no longer as wild as <a href="{VI % 'thac-pongour'}">Pongour Falls</a> (Vietnamese).</p>
<p class="tip">Prices in this guide come from travel sites updated at the end of 2026 (Merperle, Dec 2026; Hoa Dalat Travel, Oct–Nov 2026). The two agree, while many older sites still show lower prices. It is not clear whether the Fall 1 coaster ticket includes the gate ticket – check the price board at the counter before you buy.</p>
<h2 id="t2">What is there at Datanla Falls?</h2><ul>
<li><strong>The name:</strong> according to VinWonders, local ethnic people call the falls “Da Tam N’ha”, meaning “water under the leaves” – because the stream runs hidden under the forest canopy.</li>
<li><strong>Fall 1:</strong> about 20 m high (per Merperle) and closest to the gate. Walk down the steps through the pine forest, or ride the <strong>alpine coaster, about 1,200 m long</strong>, to the foot of the falls.</li>
<li><strong>Fall 3:</strong> deeper in the forest, with a <strong>coaster about 2,400 m long</strong>; the Fall 3 coaster ticket includes a visit to Fall 3. Children going to Fall 3 must be accompanied by an adult.</li>
<li><strong>Zipline (about 1,500 m) and high-ropes course:</strong> fly across the forest on a cable, with separate admission hours (zipline about 8:00 – 15:30, high-ropes about 8:00 – 14:00).</li>
<li><strong>Canyoning:</strong> abseiling, climbing and sliding down the falls with a guide; tours last about 5–6 hours and start in the morning (about 8:00 – 11:00). See also <a href="../tour-mao-hiem-da-lat/index.html">adventure tours in Da Lat</a>.</li>
<li><strong>Pine forest and walking paths:</strong> even without any rides, walking down the steps to Fall 1 and sitting by the water is worth it – especially early in the morning, before tour groups arrive.</li>
</ul>
<h2 id="t3">Ticket prices 2026 (reference)</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Adults</th><th>Children</th></tr></thead><tbody>
<tr><td>Fall 1 sightseeing ticket</td><td>80,000 VND</td><td>50,000 VND</td></tr>
<tr><td>Fall 1 coaster – one way (walk back up)</td><td>110,000 VND</td><td>no information yet</td></tr>
<tr><td>Fall 1 coaster – return</td><td>130,000 VND</td><td>90,000 VND</td></tr>
<tr><td>Fall 3 coaster – return (includes Fall 3 visit)</td><td>250,000 VND</td><td>150,000 VND</td></tr>
<tr><td>Zipline 1,500 m (includes Fall 3 visit)</td><td colspan="2">1,000,000 VND per person</td></tr>
<tr><td>Canyoning (5–6 hours)</td><td colspan="2">1,886,000 VND per person</td></tr>
</tbody></table></div>
<ul>
<li><strong>Children on the coaster:</strong> from 3 years old and at least 90 cm tall (per Merperle).</li>
<li><strong>Price sources:</strong> Merperle (updated 13 Dec 2026, prices checked Oct 2026) and Hoa Dalat Travel (Oct–Nov 2026) list the same figures. Some other sites (including articles updated in 2026) still show a 30,000–50,000 VND gate ticket and a 170,000 VND return coaster – most likely an old price list.</li>
<li><strong>Buy tickets at the official counter</strong> inside the tourist area, not from touts on the road.</li>
</ul>
<h2 id="t4">Opening hours and when to go</h2><ul>
<li><strong>Hours:</strong> 2026 sites say the area welcomes visitors from about 7:15 (or 7:30) to 17:00 and stops selling gate tickets after 16:30. This is not official information – call the hotline first if you arrive close to closing time.</li>
<li><strong>Arrive early (before 9:00):</strong> at weekends, holidays and Tet the coaster queue can be long; early mornings are quieter and cooler.</li>
<li><strong>Dry season (about November – April):</strong> VinWonders recommends this season – clear skies and dry steps, good for families with small children. December and Tet 2027 have lovely weather but big crowds; see <a href="../da-lat-thang-nao-dep-nhat/index.html">the best time to visit Da Lat</a>.</li>
<li><strong>Rainy season (about May – October):</strong> the falls are stronger and prettier, but it often rains in the afternoon – go in the morning; outdoor rides may pause in heavy rain.</li>
</ul>
<h2 id="t5">Getting there</h2><ul>
<li><strong>From the centre:</strong> follow 3 Thang 4 street out to Prenn Pass (Highway 20, towards Lien Khuong airport); the gate is on the right, about 5 km.</li>
<li><strong>Scooter:</strong> the most convenient, with parking at the gate. Prenn Pass is a four-lane road with many trucks and buses – ride slowly and keep to your lane. See <a href="../thue-xe-may-da-lat/index.html">motorbike rental in Da Lat</a>.</li>
<li><strong>Taxi or ride-hailing:</strong> about 15 minutes from the centre. See <a href="../taxi-da-lat/index.html">taxis in Da Lat</a>.</li>
<li><strong>Tours:</strong> many Da Lat day tours combine Datanla with Truc Lam Monastery and Tuyen Lam Lake – see <a href="../tour-da-lat-1-ngay/index.html">Da Lat day tours</a>.</li>
<li><strong>On the way to the airport:</strong> Datanla sits right on Highway 20 towards Lien Khuong, so you can stop after checking out – see <a href="../san-bay-lien-khuong-ve-da-lat/index.html">Lien Khuong airport to Da Lat</a>.</li>
</ul>
<h2 id="t6">Safety tips</h2><ul>
<li><strong>Coaster:</strong> follow staff instructions, keep your distance from the car in front and never stop on the track. Per Merperle, the new tracks have distance sensors and automatic braking – but riders still need to pay attention.</li>
<li><strong>Zipline:</strong> not for older people, pregnant women or people with heart disease, high blood pressure or epilepsy; do not hold phones or other items while riding.</li>
<li><strong>Canyoning:</strong> only go with an operator that has guides and proper equipment; there have been accidents on unofficial tours and with people jumping from the cliffs.</li>
<li><strong>Do not swim in the stream or jump from rocks,</strong> and do not climb off the paths; the rocks around the falls are always wet and mossy.</li>
<li><strong>Wear shoes with good grip,</strong> and bring a light raincoat and water; older visitors should take the return coaster rather than climbing the steps back up.</li>
<li><strong>Take your rubbish with you,</strong> and do not carve names into trees or rocks.</li>
</ul>
<h2 id="t7">Nearby</h2><ul>
<li><strong>Truc Lam Monastery</strong> – about 1.7–2.6 km (sources differ). See <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">Da Lat cable car and Truc Lam Monastery</a>.</li>
<li><strong>Tuyen Lam Lake</strong> – about 2.2–4.2 km depending on where you go on the lake; a good morning combination. See <a href="../ho-tuyen-lam-da-lat/index.html">Tuyen Lam Lake</a>.</li>
<li><strong>Robin Hill cable car station</strong> – about 2.8 km (per Merperle); ride the cable car over to Truc Lam Monastery.</li>
<li><strong>Prenn Falls</strong> – further south on the same Prenn Pass, about 10–15 km from the centre; see <a href="{VI % 'thac-prenn-da-lat'}">Prenn Falls</a> (Vietnamese).</li>
</ul>
'''

en_faq = [
    ('Where is Datanla Falls, and which ward is it in?', 'The falls are on Highway 20, Prenn Pass, now in Xuan Huong ward – Da Lat, Lam Dong province (old address: Ward 3, Da Lat city), about 5 km from Da Lat Market.'),
    ('How much is the Datanla Falls ticket in 2026?', 'According to sites updated at the end of 2026, the Fall 1 sightseeing ticket is about 80,000 VND for adults and 50,000 VND for children. These are reference prices – check the price board at the counter.'),
    ('How much is the Datanla alpine coaster?', 'Reference: the Fall 1 coaster is about 110,000 VND one way and 130,000 VND return for adults (children 90,000 VND return); the Fall 3 coaster is about 250,000 VND return for adults and 150,000 VND for children, including a visit to Fall 3.'),
    ('What are the opening hours of Datanla Falls?', '2026 sites say about 7:15 or 7:30 to 17:00, with gate tickets stopping after 16:30. There is no official confirmation from the operator yet.'),
    ('Can children ride the Datanla coaster?', 'Yes – per Merperle, children from 3 years old and at least 90 cm tall. On the Fall 3 coaster children must be accompanied by an adult.'),
    ('What is the difference between the Fall 1 and Fall 3 coasters?', 'The Fall 1 track is about 1,200 m and goes down to the falls near the gate; the Fall 3 track is about 2,400 m, goes deeper into the forest, and the ticket includes a visit to Fall 3.'),
    ('How long does a visit to Datanla Falls take?', 'About 1.5–2 hours if you only visit Fall 1 by coaster; half a day if you add Fall 3 or the zipline. Canyoning takes about 5–6 hours.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'What is there'), ('t3', 'Ticket prices 2026'), ('t4', 'Opening hours, when to go'),
          ('t5', 'Getting there'), ('t6', 'Safety tips'), ('t7', 'Nearby')]
en_more = [('thac-da-lat', 'Da Lat waterfalls: Datanla, Prenn, Pongour'), ('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake, Da Lat'),
           ('cap-treo-da-lat-thien-vien-truc-lam', 'Cable car and Truc Lam Monastery'), ('tour-mao-hiem-da-lat', 'Adventure tours in Da Lat'),
           ('da-lat-co-gi-choi', 'Things to do in Da Lat')]
en_src = list(zip(SRC, [
    'Merperle – Datanla Falls: 2026 prices, coaster, opening hours (updated 13 Dec 2026, prices checked Oct 2026, Vietnamese)',
    'Hoa Dalat Travel – Datanla Falls 2026 (posted 23 Oct 2026, edited 18 Nov 2026: Xuan Huong ward, Fall 1 and Fall 3 coaster prices, Vietnamese)',
    'VinWonders – Datanla Waterfalls (the name Da Tam N’ha, distances to Truc Lam Monastery and Tuyen Lam Lake, dry season Nov – Apr)',
    'MIA.vn – Datanla Falls, Da Lat (Highway 20 Prenn Pass, Xuan Huong ward; older price list, Vietnamese)']))

make('en', SLUG, DATE,
     'Datanla Falls, Da Lat: 2026 ticket & coaster prices, hours | LaDo',
     'Datanla Falls, Da Lat – 2026 ticket and alpine coaster prices, opening hours, rides and tips',
     'Datanla Falls on Prenn Pass, Xuan Huong ward, about 5 km from central Da Lat: gate ticket, Fall 1 and Fall 3 coaster, zipline and canyoning prices (late 2026), hours, best season, safety and nearby sights.',
     '<strong>Datanla Falls</strong> is the closest waterfall with a tourist area to central Da Lat: it sits on Highway 20 at Prenn Pass, now in <strong>Xuan Huong ward – Da Lat, Lam Dong province</strong> (old address: Ward 3, Da Lat city), about 5 km from Da Lat Market. The falls lie in pine forest and are famous for the <strong>alpine coaster</strong> that runs through the trees to the foot of the falls, plus a zipline and canyoning for thrill-seekers. This guide covers Datanla in depth; to compare it with Prenn and Pongour, see <a href="../thac-da-lat/index.html">Da Lat\'s best waterfalls</a>.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Nature', 'Gate ticket, Fall 1 and Fall 3 coaster prices for 2026, zipline, canyoning, hours and safety tips.'))

# ---------------- KOREAN ----------------
ko_body = f'''<p class="contact">📞 직접 문의 – <b>다딴라 폭포 관광지 (KDL thác Datanla)</b>: <a href="tel:+84981166068">0981 166 068</a> · <a href="https://dalattourist.com.vn/" target="_blank" rel="noopener">dalattourist.com.vn</a> <small>(구글 지도 기준, 2026년 12월)</small></p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody>
<tr><td>주소</td><td>20번 국도, 쁘렌 고개, 쑤언흐엉(Xuân Hương) 동 – 달랏, 람동성 (옛 주소: 달랏시 3동)</td></tr>
<tr><td>시내에서</td><td>달랏 시장에서 약 5km, 오토바이나 택시로 약 15분</td></tr>
<tr><td>입장권 (1폭포)</td><td>참고 성인 80,000동, 어린이 50,000동 (2026년 10–12월 업데이트된 사이트 기준; 오래된 사이트는 50,000/25,000동)</td></tr>
<tr><td>1폭포 알파인 코스터</td><td>참고 성인 편도 110,000동, 왕복 130,000동; 어린이 왕복 90,000동</td></tr>
<tr><td>3폭포 알파인 코스터</td><td>참고 성인 250,000동, 어린이 150,000동 (왕복, 3폭포 관람 포함)</td></tr>
<tr><td>운영 시간</td><td>약 7:15/7:30 – 17:00; 약 16:30 이후 입장권 판매 중단 (운영사의 공식 정보는 아직 없음)</td></tr>
<tr><td>소요 시간</td><td>1폭포와 코스터만 1.5–2시간; 3폭포나 집라인을 더하면 반나절</td></tr>
<tr><td>좋은 시기</td><td>건기(약 11월 – 4월): 길이 마르고 하늘이 맑음. 우기(5월 – 10월): 수량이 많지만 미끄러움</td></tr>
</tbody></table></div>
<p><a href="{MAPS}" target="_blank" rel="noopener">📍 구글 지도 길찾기</a></p>
<p>LaDo Travel은 다딴라를 <strong>자연 점수 4/5</strong>로 평가합니다. 폭포와 소나무 숲은 진짜 자연이지만, 관광지 안에 계단, 코스터 레일, 매점이 많이 들어서 <a href="{VI % 'thac-pongour'}">퐁오 폭포(Pongour)</a>(베트남어)만큼 야생적이지는 않습니다.</p>
<p class="tip">이 글의 요금은 2026년 말 업데이트된 여행 사이트(Merperle 2026년 12월, Hoa Dalat Travel 2026년 10–11월) 기준입니다. 두 곳의 요금은 일치하지만, 아직 더 낮은 요금을 적어 둔 오래된 사이트가 많습니다. 1폭포 코스터 요금에 입장권이 포함되는지는 확실하지 않으니 매표소 요금표를 먼저 확인하세요.</p>
<h2 id="t2">다딴라 폭포에는 무엇이 있나요?</h2><ul>
<li><strong>이름:</strong> VinWonders에 따르면 현지 소수민족은 이 폭포를 “다땀냐(Đạ Tam N’ha)”, 즉 “나뭇잎 아래의 물”이라고 부릅니다. 개울이 숲 그늘 아래로 숨어 흐르기 때문입니다.</li>
<li><strong>1폭포:</strong> 높이 약 20m(Merperle 기준)로 입구에서 가장 가깝습니다. 소나무 숲 사이 계단을 걸어 내려가거나, <strong>약 1,200m 길이의 알파인 코스터</strong>를 타고 폭포 아래까지 내려갈 수 있습니다.</li>
<li><strong>3폭포:</strong> 숲 더 깊은 곳에 있으며 <strong>약 2,400m 길이의 코스터</strong>가 있습니다. 3폭포 코스터 요금에는 3폭포 관람이 포함됩니다. 3폭포에 가는 어린이는 반드시 어른과 동행해야 합니다.</li>
<li><strong>집라인(약 1,500m)과 공중 체험 코스:</strong> 줄에 매달려 숲을 가로지르며, 운영 시간이 따로 있습니다(집라인 약 8:00 – 15:30, 공중 코스 약 8:00 – 14:00).</li>
<li><strong>캐녀닝 – 폭포 하강:</strong> 가이드와 함께 로프 하강, 등반, 폭포 미끄럼을 하는 투어로 약 5–6시간, 오전(약 8:00 – 11:00)에 출발합니다. <a href="../tour-mao-hiem-da-lat/index.html">달랏 어드벤처 투어</a>도 참고하세요.</li>
<li><strong>소나무 숲과 산책로:</strong> 놀이기구를 타지 않더라도 계단을 따라 1폭포까지 걸어 내려가 물소리를 듣는 것만으로도 들를 만합니다. 특히 단체 관광객이 오기 전 이른 아침이 좋습니다.</li>
</ul>
<h2 id="t3">2026년 요금 (참고)</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>성인</th><th>어린이</th></tr></thead><tbody>
<tr><td>1폭포 관람권</td><td>80,000동</td><td>50,000동</td></tr>
<tr><td>1폭포 코스터 – 편도 (올라올 때는 도보)</td><td>110,000동</td><td>정보 없음</td></tr>
<tr><td>1폭포 코스터 – 왕복</td><td>130,000동</td><td>90,000동</td></tr>
<tr><td>3폭포 코스터 – 왕복 (3폭포 관람 포함)</td><td>250,000동</td><td>150,000동</td></tr>
<tr><td>집라인 1,500m (3폭포 관람 포함)</td><td colspan="2">1인 1,000,000동</td></tr>
<tr><td>캐녀닝 (5–6시간)</td><td colspan="2">1인 1,886,000동</td></tr>
</tbody></table></div>
<ul>
<li><strong>어린이 코스터 탑승:</strong> 3세 이상, 키 90cm 이상(Merperle 기준).</li>
<li><strong>요금 출처:</strong> Merperle(2026년 12월 13일 업데이트, 2026년 10월 요금 확인)와 Hoa Dalat Travel(2026년 10–11월)의 요금이 같습니다. 일부 다른 사이트(2026년에 업데이트된 글 포함)는 여전히 입장권 30,000–50,000동, 코스터 왕복 170,000동으로 적고 있는데, 예전 요금표일 가능성이 큽니다.</li>
<li><strong>관광지 안 공식 매표소에서 구매하세요.</strong> 길가 호객꾼에게 사지 마세요.</li>
</ul>
<h2 id="t4">운영 시간과 가기 좋은 때</h2><ul>
<li><strong>시간:</strong> 2026년 사이트들은 약 7:15(또는 7:30)부터 17:00까지 운영하고 16:30 이후 입장권 판매를 중단한다고 적고 있습니다. 공식 정보는 아니므로 마감 직전에 간다면 먼저 전화해 보세요.</li>
<li><strong>일찍 가기(9:00 이전):</strong> 주말, 공휴일, 뗏(설) 기간에는 코스터 대기 줄이 깁니다. 이른 아침이 한산하고 시원합니다.</li>
<li><strong>건기(약 11월 – 4월):</strong> VinWonders가 추천하는 시기로, 하늘이 맑고 계단이 말라 있어 어린아이와 함께하는 가족에게 좋습니다. 12월과 2027년 뗏은 날씨가 좋지만 붐빕니다.</li>
<li><strong>우기(약 5월 – 10월):</strong> 폭포 수량이 많아 더 멋지지만 오후에 비가 자주 오니 오전에 가세요. 폭우 시 야외 놀이기구가 잠시 멈출 수 있습니다.</li>
</ul>
<h2 id="t5">가는 방법</h2><ul>
<li><strong>시내에서:</strong> 3탕4(3 Tháng 4) 거리를 따라 쁘렌 고개(20번 국도, 리엔크엉 공항 방향)로 나가면 약 5km 지점 오른쪽에 입구가 있습니다.</li>
<li><strong>오토바이:</strong> 가장 편리하며 입구에 주차장이 있습니다. 쁘렌 고개는 4차선 도로로 트럭과 버스가 많으니 천천히, 차선을 지켜 달리세요. <a href="../thue-xe-may-da-lat/index.html">달랏 오토바이 렌트</a>를 참고하세요.</li>
<li><strong>택시·차량 호출 앱:</strong> 시내에서 약 15분. <a href="../taxi-da-lat/index.html">달랏 택시</a>를 참고하세요.</li>
<li><strong>투어:</strong> 많은 달랏 1일 투어가 다딴라를 쭉럼 선원, 뚜옌럼 호수와 묶습니다. <a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어</a>를 참고하세요.</li>
<li><strong>공항 가는 길에:</strong> 다딴라는 리엔크엉 방향 20번 국도 바로 옆이라 체크아웃 후 들를 수 있습니다. <a href="../san-bay-lien-khuong-ve-da-lat/index.html">리엔크엉 공항에서 달랏 가기</a>를 참고하세요.</li>
</ul>
<h2 id="t6">안전 수칙</h2><ul>
<li><strong>코스터:</strong> 직원 안내를 따르고, 앞 차와 거리를 유지하며, 레일 중간에 멈추지 마세요. Merperle에 따르면 새 레일에는 거리 감지 센서와 자동 제동 장치가 있지만, 탑승자도 계속 주의해야 합니다.</li>
<li><strong>집라인:</strong> 고령자, 임산부, 심장 질환·고혈압·뇌전증이 있는 사람은 탈 수 없습니다. 탈 때 휴대폰이나 물건을 손에 들지 마세요.</li>
<li><strong>캐녀닝:</strong> 가이드와 규격 장비를 갖춘 업체와만 가세요. 비공식 투어와 절벽에서 뛰어내린 사람에게 사고가 난 적이 있습니다.</li>
<li><strong>개울에서 수영하거나 바위에서 뛰어내리지 말고,</strong> 산책로 밖으로 나가지 마세요. 폭포 주변 바위는 늘 젖어 있고 이끼가 끼어 있습니다.</li>
<li><strong>미끄럼 방지 신발,</strong> 얇은 우비, 물을 챙기세요. 어르신은 계단을 걸어 올라오기보다 왕복 코스터를 타는 것이 좋습니다.</li>
<li><strong>쓰레기는 가져가고,</strong> 나무나 바위에 이름을 새기지 마세요.</li>
</ul>
<h2 id="t7">함께 가볼 만한 곳</h2><ul>
<li><strong>쭉럼 선원(Thiền viện Trúc Lâm)</strong> – 약 1.7–2.6km(출처마다 다름). <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">달랏 케이블카와 쭉럼 선원</a>을 참고하세요.</li>
<li><strong>뚜옌럼 호수</strong> – 호숫가 목적지에 따라 약 2.2–4.2km; 오전 일정으로 묶기 좋습니다. <a href="../ho-tuyen-lam-da-lat/index.html">뚜옌럼 호수</a>를 참고하세요.</li>
<li><strong>로빈 힐 케이블카 역</strong> – 약 2.8km(Merperle 기준); 케이블카를 타고 쭉럼 선원으로 넘어갈 수 있습니다.</li>
<li><strong>쁘렌 폭포(Prenn)</strong> – 같은 쁘렌 고개를 따라 더 남쪽, 시내에서 약 10–15km. <a href="{VI % 'thac-prenn-da-lat'}">쁘렌 폭포</a>(베트남어)를 참고하세요.</li>
</ul>
'''

ko_faq = [
    ('다딴라 폭포는 어디에 있고, 어느 동에 속하나요?', '20번 국도 쁘렌 고개 옆에 있으며, 현재 람동성 달랏 쑤언흐엉(Xuân Hương) 동에 속합니다(옛 주소: 달랏시 3동). 달랏 시장에서 약 5km입니다.'),
    ('다딴라 폭포 2026년 입장료는 얼마인가요?', '2026년 말 업데이트된 사이트 기준으로 1폭포 관람권은 성인 약 80,000동, 어린이 50,000동입니다. 참고 요금이니 매표소 요금표를 확인하세요.'),
    ('다딴라 알파인 코스터는 얼마인가요?', '참고: 1폭포 코스터는 성인 편도 약 110,000동, 왕복 130,000동(어린이 왕복 90,000동)이고, 3폭포 코스터는 왕복 성인 약 250,000동, 어린이 150,000동이며 3폭포 관람이 포함됩니다.'),
    ('다딴라 폭포 운영 시간은 어떻게 되나요?', '2026년 사이트 기준 약 7:15 또는 7:30부터 17:00까지이며, 16:30 이후 입장권 판매를 중단합니다. 운영사의 공식 정보는 아직 없습니다.'),
    ('어린이도 다딴라 코스터를 탈 수 있나요?', '네. Merperle에 따르면 3세 이상, 키 90cm 이상이면 탈 수 있습니다. 3폭포 코스터는 반드시 어른과 동행해야 합니다.'),
    ('1폭포 코스터와 3폭포 코스터는 무엇이 다른가요?', '1폭포 레일은 약 1,200m로 입구 근처 폭포까지 내려가고, 3폭포 레일은 약 2,400m로 숲 더 깊이 들어가며 요금에 3폭포 관람이 포함됩니다.'),
    ('다딴라 폭포는 얼마나 걸리나요?', '코스터로 1폭포만 보면 약 1.5–2시간, 3폭포나 집라인을 더하면 반나절입니다. 캐녀닝은 약 5–6시간 걸립니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '무엇이 있나요'), ('t3', '2026년 요금'), ('t4', '운영 시간과 시기'),
          ('t5', '가는 방법'), ('t6', '안전 수칙'), ('t7', '함께 가볼 만한 곳')]
ko_more = [('thac-da-lat', '달랏 폭포 총정리'), ('ho-tuyen-lam-da-lat', '달랏 뚜옌럼 호수'),
           ('cap-treo-da-lat-thien-vien-truc-lam', '케이블카와 쭉럼 선원'), ('tour-mao-hiem-da-lat', '달랏 어드벤처 투어'),
           ('da-lat-co-gi-choi', '달랏에서 할 것')]
ko_src = list(zip(SRC, [
    'Merperle – 다딴라 폭포 2026년 요금, 코스터, 운영 시간 (2026년 12월 13일 업데이트, 2026년 10월 요금 확인, 베트남어)',
    'Hoa Dalat Travel – 다딴라 폭포 2026 (2026년 10월 23일 게시, 11월 18일 수정: 쑤언흐엉 동, 1·3폭포 코스터 요금, 베트남어)',
    'VinWonders – Datanla Waterfalls (다땀냐라는 이름, 쭉럼 선원·뚜옌럼 호수까지 거리, 건기 11–4월, 영어)',
    'MIA.vn – 달랏 다딴라 폭포 (20번 국도 쁘렌 고개, 쑤언흐엉 동; 예전 요금표, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 다딴라 폭포: 2026년 입장료·코스터 요금, 운영 시간 | LaDo',
     '달랏 다딴라 폭포 – 2026년 입장료와 알파인 코스터 요금, 운영 시간, 즐길 거리와 팁',
     '달랏 시내에서 약 5km, 쑤언흐엉 동 쁘렌 고개의 다딴라 폭포: 입장권, 1·3폭포 코스터, 집라인, 캐녀닝 요금(2026년 말), 운영 시간, 좋은 시기, 안전 수칙, 주변 명소.',
     '<strong>다딴라 폭포(Thác Datanla)</strong>는 관광지가 조성된 폭포 가운데 달랏 시내에서 가장 가깝습니다. 쁘렌 고개 20번 국도 옆, 현재 <strong>람동성 달랏 쑤언흐엉(Xuân Hương) 동</strong>(옛 주소: 달랏시 3동)에 있으며 달랏 시장에서 약 5km입니다. 소나무 숲 속 폭포로, 숲을 가로질러 폭포 아래까지 내려가는 <strong>알파인 코스터</strong>와 스릴을 즐기는 사람을 위한 집라인, 캐녀닝으로 유명합니다. 이 글은 다딴라만 자세히 다룹니다. 쁘렌, 퐁오와 비교하려면 <a href="../thac-da-lat/index.html">달랏 폭포 총정리</a>를 보세요.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('명소', '입장권, 1·3폭포 코스터 요금(2026), 집라인, 캐녀닝, 운영 시간과 안전 수칙.'))
