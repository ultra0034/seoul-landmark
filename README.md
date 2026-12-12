# 서울 명소 Lottie

![썸네일](assets/thumbnail.png)

서울 명소 27곳을 플랫 일러스트 Lottie 애니메이션으로 만든 모음이에요.
각 명소는 바닥부터 파트가 차례로 솟아오르며 살짝 튕기고, 해·구름·불빛 같은 포인트가 움직인 뒤, 끝에서 페이드아웃돼요.
여러 개를 순서대로 재생하면 명소가 하나씩 바뀌는 연출이 돼요.

- 크기: 400 × 400
- 프레임: 30fps, 120프레임(4초)
- 형식: Lottie JSON (이미지 에셋 없이 벡터만 사용)

## 미리보기

`preview/index.html`을 브라우저로 열면 27개를 한 화면에서 재생해 볼 수 있어요. 카드를 누르면 처음부터 다시 재생돼요.

## 사용법

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js"></script>
<div id="anim" style="width:200px;height:200px"></div>
<script>
  lottie.loadAnimation({
    container: document.getElementById('anim'),
    renderer: 'svg', loop: true, autoplay: true,
    path: 'lottie/01_namsan_tower.json'
  });
</script>
```

iOS(lottie-ios), Android(lottie-android), React Native(lottie-react-native)에서도 같은 JSON을 그대로 쓸 수 있어요.

## 명소 목록

| # | 명소 | 파일 |
|---|---|---|
| 1 | N서울타워 | `lottie/01_namsan_tower.json` |
| 2 | 경복궁 근정전 | `lottie/02_gyeongbokgung.json` |
| 3 | 숭례문 | `lottie/03_sungnyemun.json` |
| 4 | 롯데월드타워 | `lottie/04_lotte_world_tower.json` |
| 5 | 동대문디자인플라자 | `lottie/05_ddp.json` |
| 6 | 63빌딩 | `lottie/06_63building.json` |
| 7 | 광화문 | `lottie/07_gwanghwamun.json` |
| 8 | 흥인지문 | `lottie/08_heunginjimun.json` |
| 9 | 반포대교 달빛무지개분수 | `lottie/09_banpo_bridge.json` |
| 10 | 북촌 한옥마을 | `lottie/10_bukchon.json` |
| 11 | 청계천 | `lottie/11_cheonggyecheon.json` |
| 12 | 경복궁 경회루 | `lottie/12_gyeonghoeru.json` |
| 13 | 세빛섬 | `lottie/13_sebitseom.json` |
| 14 | 덕수궁 석조전 | `lottie/14_seokjojeon.json` |
| 15 | 국회의사당 | `lottie/15_national_assembly.json` |
| 16 | 올림픽공원 평화의 문 | `lottie/16_peace_gate.json` |
| 17 | 남산 케이블카 | `lottie/17_namsan_cable_car.json` |
| 18 | 보신각 | `lottie/18_bosingak.json` |
| 19 | 한강 유람선 | `lottie/19_hangang_cruise.json` |
| 20 | 한양도성 성곽길 | `lottie/20_hanyangdoseong.json` |
| 21 | 홍대 거리 | `lottie/21_hongdae.json` |
| 22 | 성수동 | `lottie/22_seongsu.json` |
| 23 | 강남역 | `lottie/23_gangnam_station.json` |
| 24 | 명동 | `lottie/24_myeongdong.json` |
| 25 | 삼성역 대형 스크린 | `lottie/25_samseong_screen.json` |
| 26 | 잠실 야구장 | `lottie/26_jamsil_baseball.json` |
| 27 | 별마당 도서관 | `lottie/27_starfield_library.json` |

## 직접 수정하기

모든 JSON은 `src/`의 파이썬 생성기로 만들어요. 외부 라이브러리 없이 동작해요.

```bash
python3 src/landmarks.py   # lottie/ 폴더에 JSON 다시 생성
```

- `src/lib.py`: 도형(사각형, 원, 곡선, 한옥 지붕, 구름, 별 등)과 등장·루프 모션 정의
- `src/landmarks.py`: 명소별 구성과 타이밍

색이나 형태를 바꾸려면 `landmarks.py`에서 해당 명소 함수를 고친 뒤 다시 실행하면 돼요.
