# 서상령 포트폴리오

사이트: https://seosangryeong.github.io/Portfolio/

로봇 엔지니어 서상령의 포트폴리오입니다. 첫 화면에 프로필(학력, 경력, 논문·발표·특허, 수상, 기술)이 있고, 경험마다 한 페이지씩 맡은 일·성과·문제 해결을 정리했습니다. 과정 전체는 노트 사이트에 있습니다.

- [KAERI 연구 노트](https://seosangryeong.github.io/Kaeri_note/): 한국원자력연구원 로봇응용연구실 프로젝트
- [학업 노트](https://seosangryeong.github.io/academic_note/): 대학교·대학원 수업과 대회

노트 사이트와 같은 방식으로, **Markdown**으로 쓰고 `build.py`가 HTML로 바꿉니다. push하면 GitHub Actions가 빌드해서 GitHub Pages로 배포합니다. `_site/`는 커밋하지 않습니다.

## 미리 보기

```bash
pip install markdown==3.7
python3 build.py && python3 check_site.py
python3 -m http.server -d _site 8080           # http://localhost:8080
```

## 구성

| 파일 | 내용 |
| --- | --- |
| `home.md` | 첫 화면: 사진, 소개, 학력, 경력, 논문·발표·특허, 수상, 기술. `{{experiences}}` 자리에 경험 카드가 들어감 |
| `projects/<slug>/index.md` | 경험 한 개의 페이지. 맨 위에 `title`, `nav`, `org`, `thumb`, `summary`, `tags` |
| `projects/<slug>/assets/` | 그 경험의 사진 |
| `assets/` | 프로필 사진, 파비콘 |
| `build.py` | Markdown → `_site/`. 경험 목록의 묶음·순서·기간은 `GROUPS`에서 정함 |
| `styles.css` | 스타일 (노트 사이트와 같은 디자인) |
| `check_site.py` | 깨진 링크 검사 |
| `.github/workflows/site.yml` | push·수동 실행 시 빌드·검사·GitHub Pages 배포 |

## 경험 추가하기

1. `projects/<slug>/index.md`와 `projects/<slug>/assets/`를 만든다.
2. `build.py`의 `GROUPS`에 `{'slug': '<slug>', 'period': '기간'}` 한 줄을 넣는다.
