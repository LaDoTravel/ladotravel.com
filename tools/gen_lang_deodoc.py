"""Bản tiếng Anh + tiếng Hàn của /blog/di-deo-doc-da-lat-an-toan/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'di-deo-doc-da-lat-an-toan'
DATE = '2026-12-13'
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
NOTE = {'en': ' (Vietnamese)', 'ko': ' (베트남어)'}


def L(lang, slug, text):
    """Link tới bản cùng ngôn ngữ nếu có, nếu chưa có thì tới bài tiếng Việt kèm ghi chú."""
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="../../../blog/%s/index.html">%s</a>%s' % (slug, text, NOTE[lang])


SRC = [
    'https://vnexpress.net/mat-phanh-va-cach-phong-tranh-4878302.html',
    'https://vtcnews.vn/kinh-nghiem-di-xe-tay-ga-qua-deo-doc-ar915940.html',
    'https://plo.vn/lam-gi-de-giu-an-toan-khi-do-deo-bang-xe-may-tay-ga-post521749.html',
    'https://vietnamnet.vn/bi-kip-do-deo-xe-tay-ga-mot-cach-an-toan-525009.html',
    'https://vnexpress.net/phanh-xe-may-de-khong-bi-nga-2196266.html',
    'https://baohatinh.vn/nhung-luu-y-khi-xe-bi-mat-phanh-luc-do-deo-post304945.html',
    'https://cdn.honda.com.vn/training-material-video-customer/July2026/sjiciGQpAVDLTK0buJsf.pdf',
]

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = f'''
<h2 id="t1">Check your vehicle before a mountain pass</h2>
<ul>
<li><strong>Brakes:</strong> squeeze and release several times to catch a sticking or broken cable. With mechanical (drum) brakes, the lever should travel freely about 2–2.5 cm before it bites; with hydraulic (disc) brakes, the brake fluid must be above the minimum mark – according to Honda Vietnam's pre-ride inspection guide.</li>
<li><strong>Tyres:</strong> not worn bald, not cracked, properly inflated.</li>
<li><strong>Lights, horn, indicators:</strong> all working – the passes around Da Lat are often foggy early in the morning and late in the afternoon.</li>
<li><strong>Throttle and handlebars:</strong> the throttle must snap back when released, and the steering must have no play.</li>
</ul>

<h2 id="t2">Renting: don't accept a bike that is too old</h2>
<ol>
<li><strong>Test ride a short loop</strong> at the shop: try the front and rear brakes at low speed and listen for squealing or a loose feel.</li>
<li><strong>Refuse a bike</strong> with worn tyres, brakes that only bite when the lever touches the grip, broken lights or a sticky throttle – ask for another one. A reputable shop will swap it.</li>
<li><strong>Take photos and a video of the bike</strong> when you pick it up, to avoid disputes when you return it.</li>
<li><strong>Long pass rides (Ta Nung, Langbiang, Cau Dat, riding to Nha Trang):</strong> tell the shop in advance so they give you a strong bike with good brakes; if you are not used to mountain passes, choose a manual-gear bike or rent a vehicle with a driver.</li>
</ol>
<p>Rental shops, prices and paperwork: {e('thue-xe-may-da-lat', 'scooter rental in Da Lat')}, {e('thue-xe-da-lat', 'vehicle rental in Da Lat')}.</p>

<h2 id="t3">Going downhill on a manual-gear motorbike</h2>
<ul>
<li><strong>Shift down to a low gear</strong> (1st or 2nd) before a long descent so the engine holds the bike back – many experienced riders follow the rule <em>"go down in the gear you went up in"</em>: whatever gear you used climbing a hill, use the same gear coming down.</li>
<li><strong>Brake in short pulses</strong> when the bike starts to speed up; don't hold the brakes the whole way.</li>
<li><strong>Don't switch off the engine or coast in neutral</strong> – you lose all engine braking.</li>
</ul>

<h2 id="t4">Going downhill on an automatic scooter</h2>
<p>Automatic scooters <strong>have no low gear</strong> for engine braking like a manual bike, so many riders squeeze both front and rear brakes all the way down. That is the most dangerous habit: the brakes heat up and can stop working.</p>
<ul>
<li><strong>Keep to about 20–30 km/h</strong> on descents; go too fast and the clutch can no longer hold you back.</li>
<li><strong>Keep a little throttle on</strong> so the clutch stays engaged – that is how a scooter "engine brakes". At very low speed (about 15 km/h or below) a scooter's clutch disengages and the bike rolls freely, so don't close the throttle completely from the top of the hill.</li>
<li><strong>Brake intermittently</strong>, front and rear, then release to let the brakes cool; avoid holding them on continuously.</li>
<li><strong>Hairpin bends:</strong> slow right down <em>before</em> the bend and only open the throttle again on the way out; don't brake hard while leaning.</li>
<li><strong>Long descents:</strong> stop for about 10–15 minutes to let the bike cool down.</li>
</ul>

<h2 id="t5">Going downhill by car</h2>
<ul>
<li><strong>Automatic:</strong> select a low gear (L or 1, 2 on the gear lever) or use the paddle shifters so the engine brakes.</li>
<li><strong>Manual:</strong> shift down, keep the clutch engaged, don't coast with the clutch pressed.</li>
<li><strong>Don't ride the brake pedal</strong> all the way down – press when the car speeds up, then release.</li>
<li>With a full car and lots of luggage, shift down even earlier.</li>
</ul>

<h2 id="t6">If your brakes feel weak</h2>
<ol>
<li>Stay calm, keep the vehicle straight and in lane, and avoid sudden steering.</li>
<li><strong>Manual bike or car:</strong> shift down gradually so the engine brakes.</li>
<li><strong>Car:</strong> pull the handbrake <strong>slowly</strong>, increasing the force gradually – don't yank it, or the rear wheels may lock and the back may slide out.</li>
<li>Turn on the hazard lights and use the horn to warn others; look for an uphill stretch or escape lane to lose speed.</li>
<li>Stop completely and wait for the brakes to cool, then call the rental shop or a recovery service – don't try to carry on.</li>
</ol>

<h2 id="t7">Mountain passes and steep roads around Da Lat</h2>
<ul>
<li><strong>Prenn Pass</strong> (the gateway from the airport and Bao Loc) and <strong>Mimosa Pass</strong> – reopened after repairs in late 2025 – early 2026; see {e('di-da-lat-bang-gi', 'how to get to Da Lat')}.</li>
<li><strong>Ta Nung Pass</strong> (provincial road 725, to the west) – many slopes; in the rainy season it can have landslides and be slippery: {e('deo-ta-nung-da-lat', 'Ta Nung Pass')}.</li>
<li><strong>The climbs to the cloud-hunting hills</strong> (Da Phu, Thien Phuc Duc) and the road up to Mong Dao Nguyen – the last stretch is a steep dirt track, foggy in the early morning: {e('san-may-da-lat', 'cloud hunting in Da Lat')}.</li>
<li><strong>Radar Peak on Langbiang</strong> – take the tourist area's jeep instead of riding up yourself: {e('xe-jeep-da-lat', 'jeeps in Da Lat')}.</li>
</ul>
<p class="note">This guide summarises techniques from safe-driving articles in VnExpress, VTC News and Phap Luat TP.HCM and from Honda Vietnam's vehicle inspection guide. It is general advice; if you are not used to mountain roads, rent a vehicle with a driver.</p>
'''
en_faq = [
    ('How do I ride an automatic scooter safely down a mountain pass?', 'Keep to about 20–30 km/h, keep a little throttle on so the clutch stays engaged (engine braking), brake intermittently with both front and rear and then release, and never hold the brakes on continuously because they will overheat and can stop working. On long descents, stop for 10–15 minutes to let the bike cool.'),
    ('Which gear should I use going downhill on a manual motorbike?', 'A low gear, usually 1st or 2nd, so the engine holds the bike back; many riders use the gear they climbed in. Don\'t switch off the engine or coast in neutral.'),
    ('What should I check when renting a motorbike in Da Lat?', 'Ride a short test loop, try the front and rear brakes, check the tyres for wear, check that the lights and horn work and that the throttle snaps back. If the brakes are loose or the tyres worn, ask for another bike; take photos of the bike when you pick it up.'),
    ('How do I drive an automatic car down a long hill?', 'Select a low gear (L or 1, 2) or use the paddle shifters so the engine brakes, press the brake only when the car speeds up and then release, and don\'t keep your foot on the brake all the way down.'),
]
en_toc = [('t1', 'Check your vehicle first'), ('t2', 'Renting: don\'t accept an old bike'), ('t3', 'Manual motorbike downhill'),
          ('t4', 'Automatic scooter downhill'), ('t5', 'Car downhill'), ('t6', 'If your brakes feel weak'), ('t7', 'Passes around Da Lat')]
en_more = [('thue-xe-may-da-lat', 'Scooter rental in Da Lat'), ('thue-xe-o-to-da-lat', 'Car rental in Da Lat'),
           ('di-da-lat-bang-gi', 'How to get to Da Lat'), ('san-may-da-lat', 'Cloud hunting in Da Lat'),
           ('nui-langbiang-da-lat', 'Langbiang Mountain'), ('tour-da-lat-1-ngay', 'Da Lat 1-day tours')]
en_src = list(zip(SRC, [
    'VnExpress – Brake failure and how to prevent it (Vietnamese)',
    'VTC News – Riding a scooter over mountain passes (Dec 2024, Vietnamese)',
    'Phap Luat TP.HCM – How to stay safe riding a scooter down a pass (Vietnamese)',
    'VietNamNet – Tips for riding a scooter downhill safely (Vietnamese)',
    'VnExpress – How to brake a motorbike without falling (Vietnamese)',
    'Ha Tinh newspaper – What to do if your brakes fail on a descent (Vietnamese)',
    'Honda Vietnam – Pre-ride vehicle inspection guide (Jul 2026, Vietnamese PDF)']))

make('en', SLUG, DATE,
     'Riding Da Lat\'s mountain passes safely: brakes, scooters, downhill | LaDo',
     'Riding Da Lat\'s mountain passes safely: brake checks, choosing a rental, going downhill on a manual bike, scooter or car',
     'Da Lat mountain passes safely: check the brakes first, refuse worn-out rentals, use a low gear on manual bikes, keep 20–30 km/h with a little throttle on scooters, L gear in cars – and what to do if the brakes fade.',
     'Da Lat is surrounded by long mountain passes and steep roads: <strong>Prenn, Mimosa, Ta Nung, Khanh Le, Bao Loc</strong> and the climbs up to the cloud-hunting hills. The two most common reasons vehicles lose their brakes going downhill are <strong>holding the brakes on continuously so they overheat</strong> and <strong>poor-quality rental bikes</strong>. This guide sums up what to check before you go, how to choose a rental, and how to go downhill correctly with each type of vehicle.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Getting around', 'Check the brakes before a pass, refuse worn-out rentals, low gear on manual bikes, 20–30 km/h with a little throttle on scooters, L gear in cars – and what to do if the brakes fade.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = f'''
<h2 id="t1">고갯길 가기 전 차량 점검</h2>
<ul>
<li><strong>브레이크:</strong> 여러 번 잡았다 놓으며 케이블이 걸리거나 끊어지지 않았는지 확인하세요. 기계식(드럼) 브레이크는 레버가 약 2–2.5cm 자유롭게 움직인 뒤 걸려야 하고, 유압식(디스크) 브레이크는 브레이크액이 최소 표시선보다 위에 있어야 합니다 – 혼다 베트남의 출발 전 점검 안내 자료 기준.</li>
<li><strong>타이어:</strong> 홈이 닳아 없어지거나 갈라지지 않았고 공기압이 충분한지.</li>
<li><strong>전조등, 경적, 방향지시등:</strong> 모두 작동하는지 – 달랏 주변 고개는 이른 아침과 해 질 무렵 안개가 자주 낍니다.</li>
<li><strong>스로틀, 핸들:</strong> 스로틀을 놓으면 저절로 돌아와야 하고 핸들에 유격이 없어야 합니다.</li>
</ul>

<h2 id="t2">렌트할 때: 너무 낡은 오토바이는 받지 마세요</h2>
<ol>
<li>가게 앞에서 <strong>한 바퀴 시운전</strong>: 저속에서 앞·뒤 브레이크를 잡아 보고 끼익 소리가 나거나 헐겁지 않은지 들어 보세요.</li>
<li>타이어가 닳았거나, 레버를 손잡이에 닿을 만큼 잡아야 브레이크가 걸리거나, 전조등이 고장 났거나, 스로틀이 뻑뻑한 오토바이는 <strong>거절하고</strong> 다른 차로 바꿔 달라고 하세요. 믿을 만한 가게는 바꿔 줍니다.</li>
<li>받을 때 <strong>오토바이 사진과 영상을 찍어</strong> 반납할 때 분쟁을 피하세요.</li>
<li><strong>먼 고갯길(따눙, 랑비앙, 꺼우닷, 나트랑 방면):</strong> 미리 가게에 말해 힘 좋고 브레이크 좋은 차를 받으세요. 고갯길이 익숙하지 않다면 수동 기어 오토바이를 고르거나 기사 포함 차량을 빌리세요.</li>
</ol>
<p>대여점, 요금, 서류: {k('thue-xe-may-da-lat', '달랏 오토바이 렌트')}, {k('thue-xe-da-lat', '달랏 차량 렌트')}.</p>

<h2 id="t3">수동 기어 오토바이로 내리막 가기</h2>
<ul>
<li>긴 내리막 전에 <strong>저단(1단 또는 2단)으로 내려</strong> 엔진이 차를 잡아 주게 하세요 – 경험 많은 운전자들은 <em>"올라간 기어로 내려온다"</em>는 원칙을 씁니다: 오르막을 몇 단으로 올라갔으면 내려올 때도 같은 단을 쓰는 것입니다.</li>
<li>속도가 붙기 시작하면 <strong>브레이크를 짧게 끊어서</strong> 잡고, 계속 쥐고 있지 마세요.</li>
<li><strong>시동을 끄거나 중립(N)으로 굴러 내려가지 마세요</strong> – 엔진 브레이크가 완전히 사라집니다.</li>
</ul>

<h2 id="t4">스쿠터(자동)로 내리막 가기</h2>
<p>스쿠터는 수동 오토바이처럼 엔진 브레이크를 걸 <strong>저단 기어가 없어서</strong>, 많은 사람들이 내리막 내내 앞·뒤 브레이크를 모두 쥐고 갑니다. 이것이 가장 위험합니다: 브레이크가 점점 달아올라 듣지 않을 수 있습니다.</p>
<ul>
<li>내리막에서는 <strong>시속 약 20–30km를 유지</strong>하세요. 너무 빠르면 클러치가 더 이상 속도를 잡아 주지 못합니다.</li>
<li><strong>스로틀을 살짝 열어</strong> 클러치가 계속 물려 있게 하세요 – 이것이 스쿠터의 "엔진 브레이크"입니다. 너무 느린 속도(약 시속 15km 이하)에서는 스쿠터 클러치가 저절로 풀려 차가 그냥 굴러가므로, 내리막 시작부터 스로틀을 완전히 놓지 마세요.</li>
<li>앞·뒤 브레이크를 <strong>끊어서</strong> 잡았다 놓아 브레이크를 식히고, 계속 쥐고 있지 마세요.</li>
<li><strong>급커브(헤어핀):</strong> 커브에 들어가기 <em>전에</em> 충분히 속도를 줄이고, 커브를 빠져나온 뒤에 스로틀을 다시 여세요. 차체를 기울인 상태에서 급브레이크를 잡지 마세요.</li>
<li><strong>긴 내리막:</strong> 약 10–15분 쉬며 차를 식히세요.</li>
</ul>

<h2 id="t5">자동차로 내리막 가기</h2>
<ul>
<li><strong>자동 변속기:</strong> 기어 레버의 저단(L 또는 1, 2)을 쓰거나 패들 시프트로 엔진 브레이크를 거세요.</li>
<li><strong>수동 변속기:</strong> 저단으로 내리고 클러치를 물린 채로, 클러치를 밟고 굴러 내려가지 마세요.</li>
<li>내리막 내내 <strong>브레이크 페달을 밟고 있지 마세요</strong> – 속도가 붙으면 밟았다가 놓으세요.</li>
<li>사람이 많이 타고 짐이 많을수록 더 일찍 저단으로 내리세요.</li>
</ul>

<h2 id="t6">브레이크가 약해졌다고 느낄 때</h2>
<ol>
<li>침착하게 차를 똑바로, 차선을 지키며 몰고 급하게 핸들을 꺾지 마세요.</li>
<li><strong>수동 오토바이, 자동차:</strong> 단계적으로 저단으로 내려 엔진 브레이크를 거세요.</li>
<li><strong>자동차:</strong> 핸드브레이크를 <strong>천천히</strong>, 점점 세게 당기세요 – 세게 확 당기면 뒷바퀴가 잠겨 꼬리가 미끄러질 수 있습니다.</li>
<li>비상등을 켜고 경적으로 다른 차에 알리며, 오르막 구간이나 비상 탈출로를 찾아 속도를 줄이세요.</li>
<li>완전히 멈춘 뒤 브레이크가 식기를 기다리고, 렌트 가게나 견인 서비스에 연락하세요 – 무리해서 계속 달리지 마세요.</li>
</ol>

<h2 id="t7">달랏 주변 고갯길과 비탈길</h2>
<ul>
<li><strong>쁘렌 고개</strong>(공항·바오록에서 들어오는 관문)와 <strong>미모사 고개</strong> – 2025년 말 – 2026년 초 보수 공사 후 다시 개통; {k('di-da-lat-bang-gi', '달랏 가는 방법')} 참고.</li>
<li><strong>따눙 고개</strong>(지방도 725, 서쪽) – 경사가 많고 우기에는 산사태가 나거나 미끄러울 수 있습니다: {k('deo-ta-nung-da-lat', '따눙 고개')}.</li>
<li><strong>운해 언덕으로 오르는 길</strong>(다푸, 티엔푹득)과 몽다오응우옌(Mộng Đào Nguyên) 가는 길 – 마지막 구간은 가파른 비포장길이고 이른 아침에 안개가 낍니다: {k('san-may-da-lat', '달랏 운해 보기')}.</li>
<li><strong>랑비앙 레이더 봉우리</strong> – 직접 몰고 올라가지 말고 관광지 지프를 타세요: {k('xe-jeep-da-lat', '달랏 지프')}.</li>
</ul>
<p class="note">이 글은 VnExpress, VTC News, Pháp Luật TP.HCM의 안전 운전 기사와 혼다 베트남의 차량 점검 자료를 정리한 것입니다. 일반적인 조언이며, 고갯길이 익숙하지 않다면 기사 포함 차량을 빌리세요.</p>
'''
ko_faq = [
    ('스쿠터로 고갯길 내리막을 안전하게 내려가려면?', '시속 약 20–30km를 유지하고, 스로틀을 살짝 열어 클러치가 물려 있게(엔진 브레이크) 하며, 앞·뒤 브레이크를 끊어서 잡았다 놓으세요. 브레이크를 계속 쥐고 있으면 달아올라 듣지 않을 수 있습니다. 긴 내리막에서는 10–15분 쉬며 차를 식히세요.'),
    ('수동 기어 오토바이로 내리막에서는 몇 단을 쓰나요?', '보통 1단이나 2단 같은 저단으로 내려 엔진이 차를 잡아 주게 합니다. 많은 운전자가 올라간 기어로 내려오는 원칙을 씁니다. 시동을 끄거나 중립으로 굴러 내려가지 마세요.'),
    ('달랏에서 오토바이를 빌릴 때 무엇을 확인해야 하나요?', '한 바퀴 시운전하며 앞·뒤 브레이크를 잡아 보고, 타이어가 닳지 않았는지, 전조등과 경적이 작동하는지, 스로틀이 저절로 돌아오는지 확인하세요. 브레이크가 헐겁거나 타이어가 닳았으면 다른 차로 바꿔 달라고 하고, 받을 때 사진을 찍어 두세요.'),
    ('자동 변속기 자동차로 긴 내리막은 어떻게 내려가나요?', '저단(L 또는 1, 2)으로 바꾸거나 패들 시프트로 엔진 브레이크를 걸고, 속도가 붙을 때만 브레이크를 밟았다 놓으세요. 내리막 내내 브레이크를 밟고 있지 마세요.'),
]
ko_toc = [('t1', '출발 전 차량 점검'), ('t2', '렌트: 낡은 차는 거절'), ('t3', '수동 오토바이 내리막'),
          ('t4', '스쿠터 내리막'), ('t5', '자동차 내리막'), ('t6', '브레이크가 약할 때'), ('t7', '달랏 주변 고갯길')]
ko_more = [('thue-xe-may-da-lat', '달랏 오토바이 렌트'), ('thue-xe-o-to-da-lat', '달랏 자동차 렌트'),
           ('di-da-lat-bang-gi', '달랏 가는 방법'), ('san-may-da-lat', '달랏 운해 보기'),
           ('tour-da-lat-1-ngay', '달랏 1일 투어'), ('lich-trinh-da-lat', '시간별 달랏 일정')]
ko_src = list(zip(SRC, [
    'VnExpress – 브레이크 고장과 예방법 (베트남어)',
    'VTC News – 스쿠터로 고갯길 가는 요령 (2024년 12월, 베트남어)',
    'Pháp Luật TP.HCM – 스쿠터로 고개를 내려갈 때 안전하게 (베트남어)',
    'VietNamNet – 스쿠터 내리막 안전 요령 (베트남어)',
    'VnExpress – 넘어지지 않는 오토바이 브레이크 잡는 법 (베트남어)',
    '하띤 신문 – 내리막에서 브레이크가 고장 났을 때 주의할 점 (베트남어)',
    '혼다 베트남 – 출발 전 차량 점검 자료 (2026년 7월, 베트남어 PDF)']))

make('ko', SLUG, DATE,
     '달랏 고갯길 안전 운전: 브레이크 점검, 스쿠터·자동차 내리막 | LaDo',
     '달랏 고갯길 안전하게 가기: 브레이크 점검, 렌트 차 고르기, 수동·스쿠터·자동차 내리막 요령',
     '달랏 고갯길 안전 운전: 출발 전 브레이크 점검, 낡은 렌트 차 거절, 수동 오토바이는 저단, 스쿠터는 스로틀을 살짝 열고 시속 20–30km, 자동차는 L단 – 브레이크가 약할 때 대처법.',
     '달랏 주변에는 긴 고갯길과 비탈길이 많습니다: <strong>쁘렌, 미모사, 따눙, 칸레, 바오록</strong> 고개와 운해 언덕으로 오르는 길입니다. 내리막에서 브레이크가 듣지 않게 되는 가장 흔한 두 가지 이유는 <strong>브레이크를 계속 잡아 과열되는 것</strong>과 <strong>품질이 나쁜 렌트 차량</strong>입니다. 이 글은 출발 전에 할 일, 렌트 차 고르는 법, 차종별 올바른 내리막 운전법을 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('교통', '고개 전 브레이크 점검, 낡은 렌트 차 거절, 수동 오토바이는 저단, 스쿠터는 시속 20–30km와 살짝 연 스로틀, 자동차는 L단 – 브레이크가 약할 때 대처법.'))
