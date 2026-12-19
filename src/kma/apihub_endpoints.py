"""기상청 APIHub endpoint 함수형 wrapper.

이 파일은 `tools/update_apihub_endpoints.py`가
`https://apihub.kma.go.kr/apiList.do`와 `generateAPIUrl.do`에서 생성합니다.
2026-05-06 기준 470개 endpoint wrapper를 포함합니다.
"""
# ruff: noqa: E501

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ._redact import credential_values, redact_exception
from .apihub import (
    ApiHubAttachment,
    ApiHubClient,
    ApiHubEndpointSpec,
    ApiHubImage,
    ApiHubResponse,
    ApiHubTextTable,
    _check_apihub_result_code,
)
from .exceptions import KmaError

APIHUB_ENDPOINTS: tuple[ApiHubEndpointSpec, ...] = (
    ApiHubEndpointSpec(
        name='kma_sfctm2',
        title='1. 지상 관측자료 조회 / 1.1 시간자료',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ01/url/kma_sfctm2.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '202211300900', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_sfctm3',
        title='1. 지상 관측자료 조회 / 1.2 시간자료(기간 조회)',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ01/url/kma_sfctm3.php',
        parameters=('tm1', 'tm2', 'stn', 'help'),
        sample_params={'tm1': '201512110100', 'tm2': '201512140000', 'stn': '108', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_sfcdd',
        title='1. 지상 관측자료 조회 / 1.3 일자료',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ01/url/kma_sfcdd.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '20150715', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_sfcdd3',
        title='1. 지상 관측자료 조회 / 1.4 일자료(기간 조회)',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ01/url/kma_sfcdd3.php',
        parameters=('tm1', 'tm2', 'stn', 'help'),
        sample_params={'tm1': '20151211', 'tm2': '20151214', 'stn': '108', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_sfctm5',
        title='1. 지상 관측자료 조회 / 1.5 요소별 조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ01/url/kma_sfctm5.php',
        parameters=('tm2', 'obs', 'stn', 'disp', 'help'),
        sample_params={'tm2': '201504060900', 'obs': 'TA', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'obs'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_norm1',
        title='2. 지상 평년값 조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ01/url/sfc_norm1.php',
        parameters=('norm', 'tmst', 'stn', 'MM1', 'DD1', 'MM2', 'DD2'),
        sample_params={'norm': 'D', 'tmst': '2021', 'stn': '0', 'MM1': '5', 'DD1': '1', 'MM2': '5', 'DD2': '2'},
        query_parts=(('named', 'norm'), ('named', 'tmst'), ('named', 'stn'), ('named', 'MM1'), ('named', 'DD1'), ('named', 'MM2'), ('named', 'DD2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_year_sumry',
        title='3. 지상기상연보 조회 / 3.1 연요약자료조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getYearSumry',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_year_sumry2',
        title='3. 지상기상연보 조회 / 3.2 연요약자료(2)조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getYearSumry2',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_avg_ta_anamaly',
        title='3. 지상기상연보 조회 / 3.3 평균기온평년차조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getAvgTaAnamaly',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_rn_anamaly',
        title='3. 지상기상연보 조회 / 3.4 강수량평년차',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getRnAnamaly',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_stn_phnmn_data',
        title='3. 지상기상연보 조회 / 3.5 지점별현상데이터조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getStnPhnmnData',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'station': '140'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_stn_phnmn_data2',
        title='3. 지상기상연보 조회 / 3.6 지점별현상데이터(2)조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getStnPhnmnData2',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'station': '140'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_stn_phnmn_data3',
        title='3. 지상기상연보 조회 / 3.7 지점별현상데이터(3)조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getStnPhnmnData3',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'station': '140'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_mtly_info_service_get_note',
        title='4. 지상기상월보 조회 / 4.1 일러두기조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcMtlyInfoService/getNote',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_mtly_info_service_get_sfc_stn_lst_tbl',
        title='4. 지상기상월보 조회 / 4.2 지상관측지점일람표조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcMtlyInfoService/getSfcStnLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_mtly_info_service_get_mm_sumry',
        title='4. 지상기상월보 조회 / 4.3 월요약자료조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcMtlyInfoService/getMmSumry',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_mtly_info_service_get_mm_sumry2',
        title='4. 지상기상월보 조회 / 4.4 월요약자료(2)조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcMtlyInfoService/getMmSumry2',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_mtly_info_service_get_daily_wthr_data',
        title='4. 지상기상월보 조회 / 4.5 해당월의일별기상자료조회',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ02/openApi/SfcMtlyInfoService/getDailyWthrData',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '90'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='alw_sfc_sfc_ww_pnt',
        title='5. (그래픽) 지상기상현상(관서) 조회 / 5.1 현상(관서)',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        path='/api/typ03/php/alw/sfc/sfc_ww_pnt.php',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'obs': 'ww_sfc', 'tm': '202212221120', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min',
        title='1. AWS 매분자료 조회 / 1.1 AWS 매분자료',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min',
        parameters=('tm2', 'stn', 'disp', 'help'),
        sample_params={'tm2': '202302010900', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min_lst',
        title='1. AWS 매분자료 조회 / 1.2 AWS 초상온도',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min_lst',
        parameters=('tm2', 'stn', 'disp', 'help'),
        sample_params={'tm2': '202302010900', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min_cloud',
        title='1. AWS 매분자료 조회 / 1.3 AWS 운고 운량',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min_cloud',
        parameters=('tm2', 'stn', 'disp', 'help'),
        sample_params={'tm2': '202302010900', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min_ca2',
        title='1. AWS 매분자료 조회 / 1.4 AWS 운고 운량(특정기간 평균 값)',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min_ca2',
        parameters=('tm2', 'itv', 'range', 'stn', 'disp', 'help'),
        sample_params={'tm2': '201503221200', 'itv': '10', 'range': '10', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'itv'), ('named', 'range'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min_ca3',
        title='1. AWS 매분자료 조회 / 1.5 AWS 운고 운량(특정기간 최소/최고 값)',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min_ca3',
        parameters=('tm2', 'itv', 'range', 'stn', 'disp', 'help'),
        sample_params={'tm2': '201503221200', 'itv': '10', 'range': '10', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'itv'), ('named', 'range'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min_vis',
        title='1. AWS 매분자료 조회 / 1.6 AWS2 시정자료',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min_vis',
        parameters=('tm2', 'stn', 'disp', 'help'),
        sample_params={'tm2': '201507140812', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min_vis3',
        title='1. AWS 매분자료 조회 / 1.7 AWS2 시정자료(평균·최소·최고 시정)',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min_vis3',
        parameters=('tm2', 'itv', 'range', 'stn', 'disp', 'help'),
        sample_params={'tm2': '201503221200', 'itv': '10', 'range': '10', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'itv'), ('named', 'range'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min_ww1',
        title='1. AWS 매분자료 조회 / 1.8 AWS2 현천자료',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min_ww1',
        parameters=('tm2', 'itv', 'range', 'stn', 'help'),
        sample_params={'tm2': '201503221200', 'itv': '60', 'range': '60', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'itv'), ('named', 'range'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_min_ww2',
        title='1. AWS 매분자료 조회 / 1.9 AWS2 현천, 분석',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws2_min_ww2',
        parameters=('tm2', 'itv', 'range', 'stn', 'disp', 'help'),
        sample_params={'tm2': '201503221200', 'itv': '10', 'range': '10', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'itv'), ('named', 'range'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_min_mob',
        title='2. 이동형 관측자료 조회 / 2.1 이동형 관측자료',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/cgi-bin/url/nph-aws3_min_mob',
        parameters=('tm1', 'tm2', 'stn', 'disp', 'help'),
        sample_params={'tm1': '202108011455', 'tm2': '202108011500', 'stn': '', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='awsh',
        title='3. AWS 시간통계 자료 조회 / 3.1.1 기온',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/url/awsh.php',
        parameters=('var', 'tm', 'help'),
        sample_params={'var': 'TA', 'tm': '201508121500', 'help': '1'},
        query_parts=(('named', 'var'), ('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='awsh_2',
        title='3. AWS 시간통계 자료 조회 / 3.1.6 정시자료',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/url/awsh.php',
        parameters=('tm', 'help'),
        sample_params={'tm': '201508121500', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_aws_day',
        title='4. 지상 및 AWS 일통계 자료 조회 / 4.1 요소별 조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ01/url/sfc_aws_day.php',
        parameters=('tm2', 'obs', 'stn', 'disp', 'help'),
        sample_params={'tm2': '20150406', 'obs': 'ta_max', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm2'), ('named', 'obs'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws_yearly_info_service_get_stnby_mm_sumry',
        title='5. 방재기상연보 조회 / 5.1 지점별월요약자료조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ02/openApi/AwsYearlyInfoService/getStnbyMmSumry',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '96'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws_yearly_info_service_get_year_sumry',
        title='5. 방재기상연보 조회 / 5.2 연요약자료조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ02/openApi/AwsYearlyInfoService/getYearSumry',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws_yearly_info_service_get_aws_stn_lst_tbl',
        title='5. 방재기상연보 조회 / 5.3 방재기상관측지점일람표조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ02/openApi/AwsYearlyInfoService/getAwsStnLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws_yearly_info_service_get_note',
        title='5. 방재기상연보 조회 / 5.4 일러두기조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ02/openApi/AwsYearlyInfoService/getNote',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws_mtly_info_service_get_daily_aws_data',
        title='6. 방재기상월보 조회 / 6.1 일별방재기상관측자료조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ02/openApi/AwsMtlyInfoService/getDailyAwsData',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '129'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws_mtly_info_service_get_mm_sumry',
        title='6. 방재기상월보 조회 / 6.2 월요약자료조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ02/openApi/AwsMtlyInfoService/getMmSumry',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws_mtly_info_service_get_aws_stn_lst_tbl',
        title='6. 방재기상월보 조회 / 6.3 방재기상관측지점일람표조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ02/openApi/AwsMtlyInfoService/getAwsStnLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws_mtly_info_service_get_note',
        title='6. 방재기상월보 조회 / 6.4 일러두기조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ02/openApi/AwsMtlyInfoService/getNote',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='alw_aws_aws_ww_pnt',
        title='7. (그래픽) 지상기상현상(관서) 조회 / 7.1 현상(현천계)',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/php/alw/aws/aws_ww_pnt.php',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'obs': 'ww_vis', 'tm': '202212221120', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_aws_day_img1',
        title='8. (그래픽) 일기상통계 조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws3/nph-aws_day_img1',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'zoom_level', 'zoom_x', 'zoom_y'),
        sample_params={'obs': 'rn_day', 'tm': '202212221315', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000'},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_aws_min_img1',
        title='9. (그래픽) AWS 분포도 조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws3/nph-aws_min_img1',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov', '_DT'),
        sample_params={'obs': 'rn_ex', 'tm': '202305021355', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'D3', 'grid': '2', 'legend': '1', 'size': '330.00', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': '', '_DT': 'RSW:RNEX'},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov'), ('named', '_DT')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_aws_min_img2',
        title='9. (그래픽) AWS 분포도 조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws3/nph-aws_min_img2',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'ws_ms', 'map', 'grid', 'legend'),
        sample_params={'obs': 'wv_10m', 'tm': '202305021405', 'val': '1', 'stn': '1', 'obj': 'mq', 'ws_ms': 'kh', 'map': 'D3', 'grid': '2', 'legend': '1'},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'ws_ms'), ('named', 'map'), ('named', 'grid'), ('named', 'legend')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='alw_aws_aws_obs_pnt',
        title='9. (그래픽) AWS 분포도 조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/php/alw/aws/aws_obs_pnt.php',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'itv'),
        sample_params={'obs': 'vs', 'tm': '202305030945', 'val': '1', 'stn': '1', 'obj': 'bn', 'map': 'D3', 'grid': '2', 'legend': '1', 'size': '330.00', 'itv': '10'},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='alw_sea_sea_obs_pnt',
        title='9. (그래픽) AWS 분포도 조회',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/php/alw/sea/sea_obs_pnt.php',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov', '_DT'),
        sample_params={'obs': 'sea_wh', 'tm': '202305030950', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'D3', 'grid': '2', 'legend': '1', 'size': '330.00', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': '', '_DT': 'RSW:SEAWH'},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov'), ('named', '_DT')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_awsm_tms_h06',
        title='10. (그래픽) AWS 시계열 조회 / 10.1 6시간',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws3/nph-awsm_tms_h06',
        parameters=('arg1', 'arg2', 'arg3', 'arg4', 'arg5', 'arg6', '_DT'),
        sample_params={'arg1': '202305031000', 'arg2': '0', 'arg3': '108,419,415,421,413,408,409,414,424,406,407,416,412,411,405,404,110,423,417,418,510,889,410,509,425,401,400,403,402', 'arg4': 'm', 'arg5': '108,419,415,421,413,408,409,414,424,406,407,416,412,411,405,404,110,423,417,418,510,889,410,509,425,401,400,403,402', 'arg6': 'kh', '_DT': 'RSW:AWSCHART'},
        query_parts=(('bare', 'arg1'), ('bare', 'arg2'), ('bare', 'arg3'), ('bare', 'arg4'), ('bare', 'arg5'), ('bare', 'arg6'), ('named', '_DT')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_awsm_tms_h12',
        title='10. (그래픽) AWS 시계열 조회 / 10.2 12시간',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws3/nph-awsm_tms_h12',
        parameters=('arg1', 'arg2', 'arg3', 'arg4', 'arg5', 'arg6', 'arg7', '_DT'),
        sample_params={'arg1': '202305030900', 'arg2': '0', 'arg3': '108,419,415,421,413,408,409,414,424,406,407,416,412,411,405,404,110,423,417,418,510,889,410,509,425,401,400,403,402', 'arg4': 'm', 'arg5': '0', 'arg6': '108,419,415,421,413,408,409,414,424,406,407,416,412,411,405,404,110,423,417,418,510,889,410,509,425,401,400,403,402', 'arg7': 'kh', '_DT': 'RSW:AWSCHART'},
        query_parts=(('bare', 'arg1'), ('bare', 'arg2'), ('bare', 'arg3'), ('bare', 'arg4'), ('bare', 'arg5'), ('bare', 'arg6'), ('bare', 'arg7'), ('named', '_DT')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_nph_awsm_tms_h24',
        title='10. (그래픽) AWS 시계열 조회 / 10.3 24시간',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws2/nph-awsm_tms_h24',
        parameters=('arg1', 'arg2', 'arg3', 'arg4', 'arg5', 'arg6'),
        sample_params={'arg1': '202212291159', 'arg2': '0', 'arg3': '239,494,496,611,629', 'arg4': 'm', 'arg5': '239,494,496,611,629', 'arg6': 'ms'},
        query_parts=(('bare', 'arg1'), ('bare', 'arg2'), ('bare', 'arg3'), ('bare', 'arg4'), ('bare', 'arg5'), ('bare', 'arg6')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_nph_awsm_tms_d02',
        title='10. (그래픽) AWS 시계열 조회 / 10.4 2일',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws2/nph-awsm_tms_d02',
        parameters=('arg1', 'arg2', 'arg3', 'arg4', 'arg5', 'arg6', 'arg7'),
        sample_params={'arg1': '202212291158', 'arg2': '0', 'arg3': '239,494,496,611,629', 'arg4': 'm', 'arg5': '0', 'arg6': '239,494,496,611,629', 'arg7': 'ms'},
        query_parts=(('bare', 'arg1'), ('bare', 'arg2'), ('bare', 'arg3'), ('bare', 'arg4'), ('bare', 'arg5'), ('bare', 'arg6'), ('bare', 'arg7')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_nph_awsm_tms_d04',
        title='10. (그래픽) AWS 시계열 조회 / 10.5 4일',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws2/nph-awsm_tms_d04',
        parameters=('arg1', 'arg2', 'arg3', 'arg4', 'arg5', 'arg6'),
        sample_params={'arg1': '202212291157', 'arg2': '0', 'arg3': '239,494,496,611,629', 'arg4': 'm', 'arg5': '239,494,496,611,629', 'arg6': 'ms'},
        query_parts=(('bare', 'arg1'), ('bare', 'arg2'), ('bare', 'arg3'), ('bare', 'arg4'), ('bare', 'arg5'), ('bare', 'arg6')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_nph_awsm_tms_d08',
        title='10. (그래픽) AWS 시계열 조회 / 10.6 8일',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws2/nph-awsm_tms_d08',
        parameters=('arg1', 'arg2', 'arg3', 'arg4', 'arg5', 'arg6'),
        sample_params={'arg1': '202212291156', 'arg2': '0', 'arg3': '239,494,496,611,629', 'arg4': 'm', 'arg5': '239,494,496,611,629', 'arg6': 'ms'},
        query_parts=(('bare', 'arg1'), ('bare', 'arg2'), ('bare', 'arg3'), ('bare', 'arg4'), ('bare', 'arg5'), ('bare', 'arg6')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws2_nph_awsm_tms_d12',
        title='10. (그래픽) AWS 시계열 조회 / 10.7 12일',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws2/nph-awsm_tms_d12',
        parameters=('arg1', 'arg2', 'arg3', 'arg4', 'arg5', 'arg6'),
        sample_params={'arg1': '202212291155', 'arg2': '0', 'arg3': '239,494,496,611,629', 'arg4': 'm', 'arg5': '239,494,496,611,629', 'arg6': 'ms'},
        query_parts=(('bare', 'arg1'), ('bare', 'arg2'), ('bare', 'arg3'), ('bare', 'arg4'), ('bare', 'arg5'), ('bare', 'arg6')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_aws_day_imgp1',
        title='11. (그래픽) AWS 분포도 조회(배경지도 없음) / 11.1 일 최고기온',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws3/nph-aws_day_imgp1',
        parameters=('PROJ', 'map', 'grid', 'itv', 'dataDtlCd', 'obs', 'stn', 'size', 'STARTX', 'STARTY', 'ENDX', 'ENDY', 'ZOOMLVL', 'selWs', 'tm', 'tm_st', 'tm_ed', 'tm2'),
        sample_params={'PROJ': 'LCC', 'map': 'D', 'grid': '2', 'itv': '5', 'dataDtlCd': 'aws_ta_max_0', 'obs': 'ta_max', 'stn': '0', 'size': '320', 'STARTX': '-384032.28285233676', 'STARTY': '4878817.500765007', 'ENDX': '758967.7171476632', 'ENDY': '3778150.834098339', 'ZOOMLVL': '11', 'selWs': 'kh', 'tm': '202307121600', 'tm_st': '202307121600', 'tm_ed': '202307121600', 'tm2': '202307121600'},
        query_parts=(('named', 'PROJ'), ('named', 'map'), ('named', 'grid'), ('named', 'itv'), ('named', 'dataDtlCd'), ('named', 'obs'), ('named', 'stn'), ('named', 'size'), ('named', 'STARTX'), ('named', 'STARTY'), ('named', 'ENDX'), ('named', 'ENDY'), ('named', 'ZOOMLVL'), ('named', 'selWs'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'tm_ed'), ('named', 'tm2')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_aws_min_imgp1',
        title='11. (그래픽) AWS 분포도 조회(배경지도 없음) / 11.2 강우감지',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws3/nph-aws_min_imgp1',
        parameters=('PROJ', 'map', 'grid', 'itv', 'dataDtlCd', 'obs', 'stn', 'size', 'STARTX', 'STARTY', 'ENDX', 'ENDY', 'ZOOMLVL', 'selWs', 'tm', 'tm_st', 'tm_ed', 'tm2'),
        sample_params={'PROJ': 'LCC', 'map': 'D', 'grid': '2', 'itv': '5', 'dataDtlCd': 'aws_rn_ex_0', 'obs': 'rn_ex', 'stn': '0', 'size': '320', 'STARTX': '-384032.28285233676', 'STARTY': '4878817.500765007', 'ENDX': '758967.7171476632', 'ENDY': '3778150.834098339', 'ZOOMLVL': '11', 'selWs': 'kh', 'tm': '202307121600', 'tm_st': '202307121600', 'tm_ed': '202307121600', 'tm2': '202307121600'},
        query_parts=(('named', 'PROJ'), ('named', 'map'), ('named', 'grid'), ('named', 'itv'), ('named', 'dataDtlCd'), ('named', 'obs'), ('named', 'stn'), ('named', 'size'), ('named', 'STARTX'), ('named', 'STARTY'), ('named', 'ENDX'), ('named', 'ENDY'), ('named', 'ZOOMLVL'), ('named', 'selWs'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'tm_ed'), ('named', 'tm2')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_aws_min_imgp2',
        title='11. (그래픽) AWS 분포도 조회(배경지도 없음) / 11.3 바람벡터',
        category_id=2,
        category_name='지상관측',
        service_id=239,
        service_name='방재기상관측(AWS)',
        path='/api/typ03/cgi/aws3/nph-aws_min_imgp2',
        parameters=('PROJ', 'map', 'grid', 'itv', 'dataDtlCd', 'obs', 'stn', 'size', 'STARTX', 'STARTY', 'ENDX', 'ENDY', 'ZOOMLVL', 'selWs', 'tm', 'tm_st', 'tm_ed', 'tm2'),
        sample_params={'PROJ': 'LCC', 'map': 'D', 'grid': '2', 'itv': '5', 'dataDtlCd': 'aws_rn_ex_0', 'obs': 'rn_ex', 'stn': '0', 'size': '320', 'STARTX': '-384032.28285233676', 'STARTY': '4878817.500765007', 'ENDX': '758967.7171476632', 'ENDY': '3778150.834098339', 'ZOOMLVL': '11', 'selWs': 'kh', 'tm': '202307121600', 'tm_st': '202307121600', 'tm_ed': '202307121600', 'tm2': '202307121600'},
        query_parts=(('named', 'PROJ'), ('named', 'map'), ('named', 'grid'), ('named', 'itv'), ('named', 'dataDtlCd'), ('named', 'obs'), ('named', 'stn'), ('named', 'size'), ('named', 'STARTX'), ('named', 'STARTY'), ('named', 'ENDX'), ('named', 'ENDY'), ('named', 'ZOOMLVL'), ('named', 'selWs'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'tm_ed'), ('named', 'tm2')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ta',
        title='1. 기온 기후통계데이터 조회 / 1.1.1 기온 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ta.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ta_2',
        title='1. 기온 기후통계데이터 조회 / 1.1.4 기온 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ta.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_si',
        title='2. 일사 기후통계데이터 조회 / 2.1.1 일사 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_si.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_si_2',
        title='2. 일사 기후통계데이터 조회 / 2.1.4 일사 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_si.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ss',
        title='3. 일조 기후통계데이터 조회 / 3.1.1 일조 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ss.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ss_2',
        title='3. 일조 기후통계데이터 조회 / 3.1.4 일조 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ss.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_pa',
        title='4. 기압 기후통계데이터 조회 / 4.1.1 기압 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_pa.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_pa_2',
        title='4. 기압 기후통계데이터 조회 / 4.1.4 기압 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_pa.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_wind',
        title='5. 바람 기후통계데이터 조회 / 5.1.1 바람 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_wind.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_wind_2',
        title='5. 바람 기후통계데이터 조회 / 5.1.4 바람 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_wind.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_td',
        title='6. 이슬점온도 기후통계데이터 조회 / 6.1.1 이슬점온도 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_td.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_td_2',
        title='6. 이슬점온도 기후통계데이터 조회 / 6.1.4 이슬점온도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_td.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ts',
        title='7. 지면온도 기후통계데이터 조회 / 7.1.1 지면온도 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ts.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ts_2',
        title='7. 지면온도 기후통계데이터 조회 / 7.1.4 지면온도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ts.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_tg',
        title='8. 초상온도 기후통계데이터 조회 / 8.1.1 초상온도 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_tg.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_tg_2',
        title='8. 초상온도 기후통계데이터 조회 / 8.1.4 초상온도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_tg.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_te',
        title='9. 지중온도 기후통계데이터 조회 / 9.1.1 지중온도 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_te.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_te_2',
        title='9. 지중온도 기후통계데이터 조회 / 9.1.4 지중온도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_te.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_rhm',
        title='10. 습도 기후통계데이터 조회 / 10.1.1 습도 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_rhm.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_rhm_2',
        title='10. 습도 기후통계데이터 조회 / 10.1.4 습도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_rhm.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_pv',
        title='11. 증기압 기후통계데이터 조회 / 11.1.1 증기압 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_pv.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_pv_2',
        title='11. 증기압 기후통계데이터 조회 / 11.1.4 증기압 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_pv.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_cloud',
        title='12. 구름 기후통계데이터 조회 / 12.1.1 구름 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_cloud.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_cloud_2',
        title='12. 구름 기후통계데이터 조회 / 12.1.4 구름 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_cloud.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_vs',
        title='13. 시정 기후통계데이터 조회 / 13.1.1 시정 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_vs.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_vs_2',
        title='13. 시정 기후통계데이터 조회 / 13.1.4 시정 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_vs.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_rn',
        title='14. 강수량 기후통계데이터 조회 / 14.1.1 강수량 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_rn.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_rn_2',
        title='14. 강수량 기후통계데이터 조회 / 14.1.4 강수량 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_rn.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_sd',
        title='15. 적설 기후통계데이터 조회 / 15.1.1 적설 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_sd.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_sd_2',
        title='15. 적설 기후통계데이터 조회 / 15.1.4 적설 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_sd.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ev',
        title='16. 증발량 기후통계데이터 조회 / 16.1.1 증발량 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ev.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ev_2',
        title='16. 증발량 기후통계데이터 조회 / 16.1.4 증발량 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ev.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ydst',
        title='17. 황사 기후통계데이터 조회 / 17.1.1 황사 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ydst.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_ydst_2',
        title='17. 황사 기후통계데이터 조회 / 17.1.4 황사 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_ydst.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_fog',
        title='18. 안개 기후통계데이터 조회 / 18.1.1 안개 기후통계 데이터 일자료 조회(전체지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_fog.php',
        parameters=('tm1', 'tm2', 'stn_id', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'stn_id': '0', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn_id'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sts_fog_2',
        title='18. 안개 기후통계데이터 조회 / 18.1.4 안개 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)',
        category_id=2,
        category_name='지상관측',
        service_id=1131,
        service_name='기후통계',
        path='/api/typ01/url/sts_fog.php',
        parameters=('tm1', 'tm2', 'lat', 'lon', 'help', 'disp'),
        sample_params={'tm1': '20250201', 'tm2': '20250201', 'lat': '36.5', 'lon': '126.5', 'help': '1', 'disp': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lat'), ('named', 'lon'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nko_sfctm',
        title='1. 북한 지상 자료 조회 / 1.1 북한 지상관측',
        category_id=2,
        category_name='지상관측',
        service_id=240,
        service_name='북한기상관측',
        path='/api/typ01/url/nko_sfctm.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '201703300900', 'stn': '', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_nko_norm1',
        title='2. 북한 지상 평년값 조회',
        category_id=2,
        category_name='지상관측',
        service_id=240,
        service_name='북한기상관측',
        path='/api/typ01/url/sfc_nko_norm1.php',
        parameters=('norm', 'tmst', 'stn', 'MM1', 'DD1', 'MM2', 'DD2'),
        sample_params={'norm': 'D', 'tmst': '2011', 'stn': '0', 'MM1': '5', 'DD1': '1', 'MM2': '5', 'DD2': '2'},
        query_parts=(('named', 'norm'), ('named', 'tmst'), ('named', 'stn'), ('named', 'MM1'), ('named', 'DD1'), ('named', 'MM2'), ('named', 'DD2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kma_pm10',
        title='1. 기상청 PM10 관측자료 조회',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ01/url/kma_pm10.php',
        parameters=('tm1', 'tm2'),
        sample_params={'tm1': '201708011215', 'tm2': '201708011230'},
        query_parts=(('named', 'tm1'), ('named', 'tm2')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='stn_pm10_inf',
        title='2. 황사관측자료 조회 / 2.1 황사지점정보',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ01/url/stn_pm10_inf.php',
        parameters=('inf', 'stn', 'tm', 'help'),
        sample_params={'inf': 'kma', 'stn': '', 'tm': '201011110000', 'help': '1'},
        query_parts=(('named', 'inf'), ('named', 'stn'), ('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dst_pm10_tm',
        title='2. 황사관측자료 조회 / 2.2 황사(PM10) 관측자료',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ01/url/dst_pm10_tm.php',
        parameters=('tm', 'org', 'stn', 'data', 'mode', 'help'),
        sample_params={'tm': '201012310900', 'org': "'kma'", 'stn': '', 'data': '', 'mode': '1', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'org'), ('named', 'stn'), ('named', 'data'), ('named', 'mode'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dst_pm10_tm_2',
        title='2. 황사관측자료 조회 / 2.2 황사(PM10) 관측자료',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ01/url/dst_pm10_tm.php',
        parameters=('tm', 'org'),
        sample_params={'tm': '201012310900', 'org': ''},
        query_parts=(('named', 'tm'), ('named', 'org')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dst_pm10_hr',
        title='2. 황사관측자료 조회 / 2.3 황사(PM10) 시간통계자료',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ01/url/dst_pm10_hr.php',
        parameters=('tm', 'org', 'stn', 'mode', 'help'),
        sample_params={'tm': '201012310900', 'org': "'kma'", 'stn': '', 'mode': '1', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'org'), ('named', 'stn'), ('named', 'mode'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dst_pm10_hr_2',
        title='2. 황사관측자료 조회 / 2.3 황사(PM10) 시간통계자료',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ01/url/dst_pm10_hr.php',
        parameters=('tm', 'org'),
        sample_params={'tm': '201012310900', 'org': ''},
        query_parts=(('named', 'tm'), ('named', 'org')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ydst_info_service_get_ydst_satlit_img',
        title='3. 황사정보(위성영상, 일기도, 관측자료) 조회서비스 / 3.1 황사위성영상조회',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ02/openApi/YdstInfoService/getYdstSatlitImg',
        parameters=('pageNo', 'numOfRows', 'dataType', 'time'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'time': '202409060000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'time')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ydst_info_service_get_ydst_obs',
        title='3. 황사정보(위성영상, 일기도, 관측자료) 조회서비스 / 3.2 황사관측조회',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ02/openApi/YdstInfoService/getYdstObs',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ydst_info_service_get_ydst_sfc_chart',
        title='3. 황사정보(위성영상, 일기도, 관측자료) 조회서비스 / 3.3 황사일기도조회',
        category_id=2,
        category_name='지상관측',
        service_id=243,
        service_name='황사관측(PM10)',
        path='/api/typ02/openApi/YdstInfoService/getYdstSfcChart',
        parameters=('pageNo', 'numOfRows', 'dataType', 'time'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'time': '202409050000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'time')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='stn_snow',
        title='1. 적설관측자료 조회 / 1.1 적설관측지점',
        category_id=2,
        category_name='지상관측',
        service_id=244,
        service_name='적설관측',
        path='/api/typ01/url/stn_snow.php',
        parameters=('stn', 'tm', 'mode', 'help'),
        sample_params={'stn': '', 'tm': '201601051200', 'mode': '0', 'help': '1'},
        query_parts=(('named', 'stn'), ('named', 'tm'), ('named', 'mode'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_snow1',
        title='1. 적설관측자료 조회 / 1.2.1 적설',
        category_id=2,
        category_name='지상관측',
        service_id=244,
        service_name='적설관측',
        path='/api/typ01/url/kma_snow1.php',
        parameters=('sd', 'tm', 'help'),
        sample_params={'sd': 'tot', 'tm': '201412051800', 'help': '1'},
        query_parts=(('named', 'sd'), ('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_snow2',
        title='1. 적설관측자료 조회 / 1.3 기간',
        category_id=2,
        category_name='지상관측',
        service_id=244,
        service_name='적설관측',
        path='/api/typ01/url/kma_snow2.php',
        parameters=('tm', 'tm_st', 'snow', 'help'),
        sample_params={'tm': '201412051800', 'tm_st': '201412040100', 'snow': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'tm_st'), ('named', 'snow'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_snow_day',
        title='1. 적설관측자료 조회 / 1.4.1 최심적설,최심신적설',
        category_id=2,
        category_name='지상관측',
        service_id=244,
        service_name='적설관측',
        path='/api/typ01/url/kma_snow_day.php',
        parameters=('sd', 'tm', 'tm_st', 'stn', 'snow', 'help'),
        sample_params={'sd': 'tot', 'tm': '20150131', 'tm_st': '20150125', 'stn': '0', 'snow': '0', 'help': '1'},
        query_parts=(('named', 'sd'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'stn'), ('named', 'snow'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_snow_day_2',
        title='1. 적설관측자료 조회 / 1.4.2 최심적설',
        category_id=2,
        category_name='지상관측',
        service_id=244,
        service_name='적설관측',
        path='/api/typ01/url/kma_snow_day.php',
        parameters=('sd', 'tm', 'tm_st', 'help'),
        sample_params={'sd': 'tot', 'tm': '20150131', 'tm_st': '20150125', 'help': '1'},
        query_parts=(('named', 'sd'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kma_sfctm_uv',
        title='1. 자외선관측자료 조회',
        category_id=2,
        category_name='지상관측',
        service_id=245,
        service_name='자외선관측',
        path='/api/typ01/url/kma_sfctm_uv.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '202203211500', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws_nph_aws_min_obj',
        title='1. AWS 객관분석 격자자료 조회',
        category_id=2,
        category_name='지상관측',
        service_id=248,
        service_name='AWS 객관분석',
        path='/api/typ01/cgi-bin/aws/nph-aws_min_obj',
        parameters=('obs', 'tm', 'obj', 'map', 'grid', 'stn', 'gov'),
        sample_params={'obs': 'ta', 'tm': '201709181230', 'obj': 'mq', 'map': 'D3', 'grid': '1', 'stn': '0', 'gov': ''},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'stn'), ('named', 'gov')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='aws_nph_sfc_obs_img',
        title='2. AWS 객관분석 분포도 조회',
        category_id=2,
        category_name='지상관측',
        service_id=248,
        service_name='AWS 객관분석',
        path='/api/typ01/cgi-bin/aws/nph-sfc_obs_img',
        parameters=('tm', 'obs', 'acc', 'val', 'stn', 'obj', 'map', 'xp', 'yp', 'lon', 'lat', 'zoom', 'size', 'legend', 'lonlat', 'typ', 'wv', 'gov'),
        sample_params={'tm': '202204050930', 'obs': 'ta', 'acc': '10', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'HD', 'xp': '350', 'yp': '850', 'lon': '', 'lat': '', 'zoom': '1.2', 'size': '600', 'legend': '1', 'lonlat': '1', 'typ': '0', 'wv': '0', 'gov': 'KMA'},
        query_parts=(('named', 'tm'), ('named', 'obs'), ('named', 'acc'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'xp'), ('named', 'yp'), ('named', 'lon'), ('named', 'lat'), ('named', 'zoom'), ('named', 'size'), ('named', 'legend'), ('named', 'lonlat'), ('named', 'typ'), ('named', 'wv'), ('named', 'gov')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_ssn',
        title='1. 계절관측 자료 조회 / 1.1.1 단일지점 전요소 기간조회',
        category_id=2,
        category_name='지상관측',
        service_id=926,
        service_name='계절관측',
        path='/api/typ01/url/sfc_ssn.php',
        parameters=('stn', 'tm1', 'tm2'),
        sample_params={'stn': '108', 'tm1': '20200101', 'tm2': '20221030'},
        query_parts=(('named', 'stn'), ('named', 'tm1'), ('named', 'tm2')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_ssn_2',
        title='1. 계절관측 자료 조회 / 1.1.2 전지점 단일요소 기간조회',
        category_id=2,
        category_name='지상관측',
        service_id=926,
        service_name='계절관측',
        path='/api/typ01/url/sfc_ssn.php',
        parameters=('stn', 'tm1', 'tm2', 'ssn'),
        sample_params={'stn': '0', 'tm1': '20210101', 'tm2': '20221030', 'ssn': '302'},
        query_parts=(('named', 'stn'), ('named', 'tm1'), ('named', 'tm2'), ('named', 'ssn')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_ssn_norm',
        title='2. 계절관측 평년자료 조회 / 2.1.1 전지점 전요소 조회',
        category_id=2,
        category_name='지상관측',
        service_id=926,
        service_name='계절관측',
        path='/api/typ01/url/sfc_ssn_norm.php',
        parameters=('tmst', 'stn', 'MM1', 'DD1', 'MM2', 'DD2'),
        sample_params={'tmst': '2011', 'stn': '0', 'MM1': '4', 'DD1': '1', 'MM2': '8', 'DD2': '2'},
        query_parts=(('named', 'tmst'), ('named', 'stn'), ('named', 'MM1'), ('named', 'DD1'), ('named', 'MM2'), ('named', 'DD2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_ssn_norm_2',
        title='2. 계절관측 평년자료 조회 / 2.1.2 전지점 단일요소 조회',
        category_id=2,
        category_name='지상관측',
        service_id=926,
        service_name='계절관측',
        path='/api/typ01/url/sfc_ssn_norm.php',
        parameters=('stn', 'MM1', 'DD1', 'MM2', 'DD2', 'ssn'),
        sample_params={'stn': '0', 'MM1': '4', 'DD1': '1', 'MM2': '8', 'DD2': '2', 'ssn': '201'},
        query_parts=(('named', 'stn'), ('named', 'MM1'), ('named', 'DD1'), ('named', 'MM2'), ('named', 'DD2'), ('named', 'ssn')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='stn_inf',
        title='1. 지상관측 지점정보 조회 / 1.1.1 지상',
        category_id=2,
        category_name='지상관측',
        service_id=317,
        service_name='지상관측 지점정보',
        path='/api/typ01/url/stn_inf.php',
        parameters=('inf', 'stn', 'tm', 'help'),
        sample_params={'inf': 'SFC', 'stn': '', 'tm': '202211300900', 'help': '1'},
        query_parts=(('named', 'inf'), ('named', 'stn'), ('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='sea_obs',
        title='1. 해양 종합 관측자료 조회 / 1.1 해양기상종합관측(해양기상부이·파고부이·표류부이 등)',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ01/url/sea_obs.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '202301241200', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_buoy2',
        title='1. 해양 종합 관측자료 조회 / 1.2 해양기상부이(기간조회)',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ01/url/kma_buoy2.php',
        parameters=('tm1', 'tm2', 'stn', 'help'),
        sample_params={'tm1': '202307231200', 'tm2': '202307241200', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_buoy',
        title='2. 기상청 부이자료 조회 / 2.1 해양기상부이',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ01/url/kma_buoy.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '202301241200', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_note',
        title='3. 해양기상월보 조회 / 3.1 일러두기조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getNote',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_buoy_lst_tbl',
        title='3. 해양기상월보 조회 / 3.2 지점일람표(부이)조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getBuoyLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_lhaws_lst_tbl',
        title='3. 해양기상월보 조회 / 3.3 지점일람표(등표)조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getLhawsLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_wave_buoy_lst_tbl',
        title='3. 해양기상월보 조회 / 3.4 지점일람표(파고부이)조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getWaveBuoyLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_obs_open_year',
        title='3. 해양기상월보 조회 / 3.5 관측개시연도조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getObsOpenYear',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2017', 'month': '02'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_buoy_mm_sumry',
        title='3. 해양기상월보 조회 / 3.6 해양기상부이월요약자료조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getBuoyMmSumry',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_buoy_mm_sumry2',
        title='3. 해양기상월보 조회 / 3.7 해양기상부이월요약자료(2)조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getBuoyMmSumry2',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_daily_buoy',
        title='3. 해양기상월보 조회 / 3.8 일별(부이)기상자료조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getDailyBuoy',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '22101'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_lhaws_mm_sumry',
        title='3. 해양기상월보 조회 / 3.9 등표기상관측장비월요약자료조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getLhawsMmSumry',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_lhaws_mm_sumry2',
        title='3. 해양기상월보 조회 / 3.10 등표기상관측장비월요약자료(2)조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getLhawsMmSumry2',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_daily_lhaws',
        title='3. 해양기상월보 조회 / 3.11 일별(등표)기상자료조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getDailyLhaws',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '955'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_wave_buoy_mm_sumry',
        title='3. 해양기상월보 조회 / 3.12 파고부이월요약자료조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getWaveBuoyMmSumry',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_wave_buoy_mm_sumry2',
        title='3. 해양기상월보 조회 / 3.13 파고부이월요약자료(2)조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getWaveBuoyMmSumry2',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sea_mtly_info_service_get_daily_wave_buoy',
        title='3. 해양기상월보 조회 / 3.14 일별(파고부이)기상자료조회',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ02/openApi/SeaMtlyInfoService/getDailyWaveBuoy',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '22441'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aws3_nph_sea_obs_imgp1',
        title='4. (그래픽) 해양관측 공간분포 조회(배경지도 없음) / 4.1 해양:파고',
        category_id=3,
        category_name='해양관측',
        service_id=249,
        service_name='해양기상부이·파고부이관측',
        path='/api/typ03/cgi/aws3/nph-sea_obs_imgp1',
        parameters=(),
        sample_params={},
        query_parts=(),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kma_lhaws',
        title='1. 기상청 등표자료 조회',
        category_id=3,
        category_name='해양관측',
        service_id=250,
        service_name='등표기상관측',
        path='/api/typ01/url/kma_lhaws.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '202301271200', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_lhaws2',
        title='1. 기상청 등표자료 조회',
        category_id=3,
        category_name='해양관측',
        service_id=250,
        service_name='등표기상관측',
        path='/api/typ01/url/kma_lhaws2.php',
        parameters=('tm1', 'tm2', 'stn', 'help'),
        sample_params={'tm1': '202211301200', 'tm2': '202212011200', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_kship',
        title='1. 기상청 기상1호/기상2000호 자료',
        category_id=3,
        category_name='해양관측',
        service_id=251,
        service_name='기상1호',
        path='/api/typ01/url/kma_kship.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'stn': '22003', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='upp_temp',
        title='1. 국내 고층(TEMP) 자료 조회 / 1.1 레윈존데관측',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ01/url/upp_temp.php',
        parameters=('tm', 'stn', 'pa', 'help'),
        sample_params={'tm': '201806210000', 'stn': '0', 'pa': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'pa'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='sea_kship_temp',
        title='1. 국내 고층(TEMP) 자료 조회 / 1.2 기상1호(레윈존데)',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ01/url/sea_kship_temp.php',
        parameters=('tm', 'stn', 'pa', 'help'),
        sample_params={'tm': '202105261200', 'stn': '0', 'pa': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'pa'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='upp_mbl_temp',
        title='1. 국내 고층(TEMP) 자료 조회 / 1.3 이동기상관측(레윈존데)',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ01/url/upp_mbl_temp.php',
        parameters=('tm', 'stn', 'pa', 'help'),
        sample_params={'tm': '201806210000', 'stn': '0', 'pa': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'pa'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='upp_raw_max',
        title='2. 국내 레윈존데 최대고도 자료 조회',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ01/url/upp_raw_max.php',
        parameters=('tm1', 'tm2', 'stn', 'help'),
        sample_params={'tm1': '20170310', 'tm2': '20170312', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='upp_idx',
        title='3. 국내 레윈존데 분석자료(안정도 등) 조회',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ01/url/upp_idx.php',
        parameters=('tm1', 'tm2', 'stn', 'help'),
        sample_params={'tm1': '2017052000', 'tm2': '2017052400', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='upp_mtly_info_service_get_note',
        title='4. 고층기상월보 조회 / 4.1 일러두기조회',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ02/openApi/UppMtlyInfoService/getNote',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='upp_mtly_info_service_get_upp_lst_tbl',
        title='4. 고층기상월보 조회 / 4.2 고층관측지점일람표조회',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ02/openApi/UppMtlyInfoService/getUppLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='upp_mtly_info_service_get_std_isbrsf_value',
        title='4. 고층기상월보 조회 / 4.3 표준등압면별일/월값조회',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ02/openApi/UppMtlyInfoService/getStdIsbrsfValue',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '47102'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='upp_mtly_info_service_get_max_wind',
        title='4. 고층기상월보 조회 / 4.4 권계면과최대풍조회',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ02/openApi/UppMtlyInfoService/getMaxWind',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='upp_mtly_info_service_get_ta_hm_level',
        title='4. 고층기상월보 조회 / 4.5 기온과습도의유의고도조회',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ02/openApi/UppMtlyInfoService/getTaHmLevel',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '47102'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='upp_mtly_info_service_get_wind_level',
        title='4. 고층기상월보 조회 / 4.6 바람유의고도조회',
        category_id=4,
        category_name='고층관측',
        service_id=254,
        service_name='레윈존데',
        path='/api/typ02/openApi/UppMtlyInfoService/getWindLevel',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '47102'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kma_wpf',
        title='1. 기상청 WindProfiler 자료 조회 / 1.1 관측자료',
        category_id=4,
        category_name='고층관측',
        service_id=255,
        service_name='연직바람관측',
        path='/api/typ01/url/kma_wpf.php',
        parameters=('tm', 'stn', 'mode', 'help'),
        sample_params={'tm': '202211301200', 'stn': '0', 'mode': 'L', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'mode'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kma_wpf_file_down',
        title='2. 기상청 WindProfiler 자료 다운로드 / 2.1.1 해당 시각의 파일',
        category_id=4,
        category_name='고층관측',
        service_id=255,
        service_name='연직바람관측',
        path='/api/typ01/url/kma_wpf_file_down.php',
        parameters=('wpf', 'stn', 'tm'),
        sample_params={'wpf': 'L', 'stn': '47095', 'tm': '201611031230'},
        query_parts=(('named', 'wpf'), ('named', 'stn'), ('named', 'tm')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='stn_wpf',
        title='2. 연직바람관측장비 지점정보 조회 / 2.1 지점정보',
        category_id=4,
        category_name='고층관측',
        service_id=319,
        service_name='고층관측 지점정보',
        path='/api/typ01/url/stn_wpf.php',
        parameters=('tm', 'stn', 'raw', 'help'),
        sample_params={'tm': '202211301200', 'stn': '0', 'raw': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'raw'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_stn_file_list',
        title='1. 레이더 파일 목록 조회 / 1.1 레이더 지점별 파일 목록',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ01/url/rdr_stn_file_list.php',
        parameters=('stn', 'rdr', 'tm', 'size'),
        sample_params={'stn': 'KWK', 'rdr': 'HSR', 'tm': '20210815', 'size': 'Y'},
        query_parts=(('named', 'stn'), ('named', 'rdr'), ('named', 'tm'), ('named', 'size')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_cmp_file_list',
        title='1. 레이더 파일 목록 조회 / 1.2 레이더 합성파일 목록',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ01/url/rdr_cmp_file_list.php',
        parameters=('cmp', 'tm'),
        sample_params={'cmp': 'HSR', 'tm': '20210815'},
        query_parts=(('named', 'cmp'), ('named', 'tm')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_cmp_inf',
        title='2. 레이더 합성자료 (500m해상도, 5분주기) 조회 / 2.1 HSR 합성파일 정보',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ01/cgi-bin/url/nph-rdr_cmp_inf',
        parameters=('tm', 'cmp', 'qcd'),
        sample_params={'tm': '201807091620', 'cmp': 'HSR', 'qcd': 'MSK'},
        query_parts=(('named', 'tm'), ('named', 'cmp'), ('named', 'qcd')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_cmp1_api',
        title='2. 레이더 합성자료 (500m해상도, 5분주기) 조회 / 2.2.1 HSR에 마스킹처리',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ01/cgi-bin/url/nph-rdr_cmp1_api',
        parameters=('tm', 'cmp', 'qcd', 'obs', 'map', 'disp'),
        sample_params={'tm': '201807091620', 'cmp': 'HSR', 'qcd': 'MSK', 'obs': 'ECHO', 'map': 'HB', 'disp': 'A'},
        query_parts=(('named', 'tm'), ('named', 'cmp'), ('named', 'qcd'), ('named', 'obs'), ('named', 'map'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_cmp1_api_2',
        title='2. 레이더 합성자료 (500m해상도, 5분주기) 조회 / 2.2.2 HSR기반 1시간 누적',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ01/cgi-bin/url/nph-rdr_cmp1_api',
        parameters=('tm', 'cmp', 'qcd', 'obs', 'acc', 'map', 'disp'),
        sample_params={'tm': '201807091620', 'cmp': 'PCPH', 'qcd': 'MSK', 'obs': 'ECHO', 'acc': '60', 'map': 'HB', 'disp': 'A'},
        query_parts=(('named', 'tm'), ('named', 'cmp'), ('named', 'qcd'), ('named', 'obs'), ('named', 'acc'), ('named', 'map'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_radar_info_service_get_comp_cappi_qcd_all',
        title='3. 행정구역별 레이더합성자료 조회 / 3.1 레이더합성장한반도조회',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ02/openApi/WthrRadarInfoService/getCompCappiQcdAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'compType', 'dataTypeCd'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'compType': 'CPP', 'dataTypeCd': 'CZ'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'compType'), ('named', 'dataTypeCd')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_radar_info_service_get_comp_cappi_qcd_area',
        title='3. 행정구역별 레이더합성자료 조회 / 3.2 레이더합성장행정구역조회',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ02/openApi/WthrRadarInfoService/getCompCappiQcdArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'compType', 'dataTypeCd', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'compType': 'CPP', 'dataTypeCd': 'CZ', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'compType'), ('named', 'dataTypeCd'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_latlon_api',
        title='4. 레이더 합성장 격자데이터 위경도 조회 / 4.1 레이더 합성장 격자데이터 위경도 조회',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ01/cgi-bin/url/nph-rdr_latlon_api',
        parameters=('cmp', 'latlon', 'disp'),
        sample_params={'cmp': 'HSR', 'latlon': 'lon', 'disp': 'A'},
        query_parts=(('named', 'cmp'), ('named', 'latlon'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_latlon_file_down',
        title='4. 레이더 합성장 격자데이터 위경도 조회 / 4.2 레이더 합성장 격자데이터 위경도 파일(NetCDF) 다운로드',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        path='/api/typ01/url/rdr_latlon_file_down.php',
        parameters=('cmp',),
        sample_params={'cmp': 'HSR'},
        query_parts=(('named', 'cmp'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_cmp_file',
        title='1. 레이더합성자료 다운로드 / 1.1.1 이진자료',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ04/url/rdr_cmp_file.php',
        parameters=('tm', 'data', 'cmp'),
        sample_params={'tm': '202107151200', 'data': 'bin', 'cmp': 'cpp'},
        query_parts=(('named', 'tm'), ('named', 'data'), ('named', 'cmp')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_radar_info_service_get_site_cappi_qcd_all',
        title='2. 행정구역별 레이더합성자료 조회 / 2.1 레이더지점별QCD한반도조회',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ02/openApi/WthrRadarInfoService/getSiteCappiQcdAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'dataTypeCd', 'siteCode', 'sweep'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'dataTypeCd': 'DZ', 'siteCode': 'BRI', 'sweep': '0'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'dataTypeCd'), ('named', 'siteCode'), ('named', 'sweep')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_radar_info_service_get_site_cappi_qcd_area',
        title='2. 행정구역별 레이더합성자료 조회 / 2.2 레이더지점별QCD행정구역조회',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ02/openApi/WthrRadarInfoService/getSiteCappiQcdArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'dataTypeCd', 'siteCode', 'sweep', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'dataTypeCd': 'DZ', 'siteCode': 'BRI', 'sweep': '0', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'dataTypeCd'), ('named', 'siteCode'), ('named', 'sweep'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_nph_rdr_cmp1_img',
        title='3. (그래픽) 레이더 분포도 조회 / 3.1 HSR 분포도',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ03/cgi/rdr/nph-rdr_cmp1_img',
        parameters=('tm', 'cmp', 'qcd', 'obs', 'color', 'aws', 'acc', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'tm': '202212221010', 'cmp': 'HSR', 'qcd': 'HSLP', 'obs': 'ECHD', 'color': 'C4', 'aws': '0', 'acc': '', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'tm'), ('named', 'cmp'), ('named', 'qcd'), ('named', 'obs'), ('named', 'color'), ('named', 'aws'), ('named', 'acc'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_nph_rdr_wis_ana_img',
        title='3. (그래픽) 레이더 분포도 조회 / 3.2 레이더 바람장(WISSDOM) 분포도 조회',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ03/cgi/rdr/nph-rdr_wis_ana_img',
        parameters=('tm', 'obs', 'wv', 'ht', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'tm': '202212221025', 'obs': 'wv', 'wv': '0', 'ht': '1400', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'tm'), ('named', 'obs'), ('named', 'wv'), ('named', 'ht'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_nph_rdr_obs_ta_h_img',
        title='3. (그래픽) 레이더 분포도 조회 / 3.3 빙결고도 분포도 조회',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ03/cgi/rdr/nph-rdr_obs_taH_img',
        parameters=('tm', 'obs', 'ta1', 'ta2', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'tm': '202212221025', 'obs': 'taH', 'ta1': '0', 'ta2': '-999', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'tm'), ('named', 'obs'), ('named', 'ta1'), ('named', 'ta2'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_nph_qpf_ana_img',
        title='3. (그래픽) 레이더 분포도 조회 / 3.4 초단기 강수예측 분포도',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ03/cgi/rdr/nph-qpf_ana_img',
        parameters=('tm', 'qpf', 'eva', 'option', 'ef', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'tm': '202212221025', 'qpf': 'M', 'eva': '1', 'option': '1', 'ef': '60', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'tm'), ('named', 'qpf'), ('named', 'eva'), ('named', 'option'), ('named', 'ef'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_nph_rdr_cmp1_imgp',
        title='4. (그래픽) 레이더 합성영상 조회(배경지도 없음) / 4.1 레이더-HSR',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ03/cgi/rdr/nph-rdr_cmp1_imgp',
        parameters=('PROJ', 'cmp', 'obs', 'qcd', 'grid', 'itv', 'tm_mode', 'data0', 'level', 'map', 'dtm', 'zoom_level', 'zoom_rate', 'zoom_x', 'zoom_y', 'auto_man', 'mode', 'umove', 'fmove', 'dmove', 'bmove', 'winnum', 'rand', 'size', 'an_frn', 'an_itv', 'river', 'road', 'city', 'gis_auto', 'stnname', 'ctrl', 'dataDtlCd', 'data1', 'data2', 'data3', 'overlay', 'color', 'effect', 'height', 'qpf', 'ef', 'legend', 'STARTX', 'STARTY', 'ENDX', 'ENDY', 'ZOOMLVL', 'selWs', 'tm', 'tm_st', 'tm_ed', 'tm2'),
        sample_params={'PROJ': 'LCC', 'cmp': 'HSP', 'obs': 'ECHD', 'qcd': 'HSLP', 'grid': '2', 'itv': '10', 'tm_mode': 'm10', 'data0': 'RCM', 'level': 'C', 'map': 'R', 'dtm': 'm0', 'zoom_level': '0', 'zoom_rate': '2', 'zoom_x': '0000000', 'zoom_y': '0000000', 'auto_man': 'a', 'mode': 'H', 'umove': '10', 'fmove': '2', 'dmove': '180', 'bmove': '10', 'winnum': '0', 'rand': '10', 'size': '320', 'an_frn': '1', 'an_itv': '1', 'river': 'on', 'road': 'on', 'city': 'on', 'gis_auto': 'on', 'stnname': 'on', 'ctrl': '0', 'dataDtlCd': 'rdr_hsr_0', 'data1': 'h01', 'data2': 'hsr', 'data3': '0', 'overlay': 'spr', 'color': 'C4', 'effect': 'N', 'height': '320', 'qpf': 'M', 'ef': '', 'legend': '1', 'STARTX': '-384032.28285233676', 'STARTY': '4878817.500765007', 'ENDX': '758967.7171476632', 'ENDY': '3778150.834098339', 'ZOOMLVL': '11', 'selWs': 'kh', 'tm': '202307201700', 'tm_st': '202307201700', 'tm_ed': '202307201700', 'tm2': '202307201700'},
        query_parts=(('named', 'PROJ'), ('named', 'cmp'), ('named', 'obs'), ('named', 'qcd'), ('named', 'grid'), ('named', 'itv'), ('named', 'tm_mode'), ('named', 'data0'), ('named', 'level'), ('named', 'map'), ('named', 'dtm'), ('named', 'zoom_level'), ('named', 'zoom_rate'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'auto_man'), ('named', 'mode'), ('named', 'umove'), ('named', 'fmove'), ('named', 'dmove'), ('named', 'bmove'), ('named', 'winnum'), ('named', 'rand'), ('named', 'size'), ('named', 'an_frn'), ('named', 'an_itv'), ('named', 'river'), ('named', 'road'), ('named', 'city'), ('named', 'gis_auto'), ('named', 'stnname'), ('named', 'ctrl'), ('named', 'dataDtlCd'), ('named', 'data1'), ('named', 'data2'), ('named', 'data3'), ('named', 'overlay'), ('named', 'color'), ('named', 'effect'), ('named', 'height'), ('named', 'qpf'), ('named', 'ef'), ('named', 'legend'), ('named', 'STARTX'), ('named', 'STARTY'), ('named', 'ENDX'), ('named', 'ENDY'), ('named', 'ZOOMLVL'), ('named', 'selWs'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'tm_ed'), ('named', 'tm2')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_nph_rdr_wis_ana_imgp',
        title='4. (그래픽) 레이더 합성영상 조회(배경지도 없음) / 4.2 레이더-바람',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ03/cgi/rdr/nph-rdr_wis_ana_imgp',
        parameters=('PROJ', 'cmp', 'obs', 'qcd', 'grid', 'itv', 'tm_mode', 'data0', 'level', 'map', 'dtm', 'zoom_level', 'zoom_rate', 'zoom_x', 'zoom_y', 'auto_man', 'mode', 'umove', 'fmove', 'dmove', 'bmove', 'winnum', 'rand', 'size', 'an_frn', 'an_itv', 'river', 'road', 'city', 'gis_auto', 'stnname', 'ctrl', 'dataDtlCd', 'data1', 'data2', 'data3', 'overlay', 'color', 'effect', 'height', 'qpf', 'ef', 'eva', 'option', 'legend', 'acc', 'sms', 'STARTX', 'STARTY', 'ENDX', 'ENDY', 'ZOOMLVL', 'selWs', 'tm', 'tm_st', 'tm_ed', 'tm2'),
        sample_params={'PROJ': 'LCC', 'cmp': 'HSR', 'obs': 'wv', 'qcd': 'NQC', 'grid': '2', 'itv': '10', 'tm_mode': 'm10', 'data0': 'RCM', 'level': 'C', 'map': 'R', 'dtm': 'm0', 'zoom_level': '0', 'zoom_rate': '2', 'zoom_x': '0000000', 'zoom_y': '0000000', 'auto_man': '1', 'mode': 'H', 'umove': '10', 'fmove': '2', 'dmove': '180', 'bmove': '10', 'winnum': '0', 'rand': '10', 'size': '320', 'an_frn': '1', 'an_itv': '1', 'river': 'on', 'road': 'on', 'city': 'on', 'gis_auto': 'on', 'stnname': 'on', 'ctrl': '0', 'dataDtlCd': 'rdr_rdr_wis_nqc_0', 'data1': 'r01', 'data2': 'rdr_wis_nqc', 'data3': '0', 'overlay': 'spr', 'color': 'C4', 'effect': 'N', 'height': '320', 'qpf': 'M', 'ef': '120', 'eva': '1', 'option': '1', 'legend': '1', 'acc': '180', 'sms': '1', 'STARTX': '-384032.28285233676', 'STARTY': '4878817.500765007', 'ENDX': '758967.7171476632', 'ENDY': '3778150.834098339', 'ZOOMLVL': '11', 'selWs': 'kh', 'tm': '202307201700', 'tm_st': '202307201700', 'tm_ed': '202307201700', 'tm2': '202307201700'},
        query_parts=(('named', 'PROJ'), ('named', 'cmp'), ('named', 'obs'), ('named', 'qcd'), ('named', 'grid'), ('named', 'itv'), ('named', 'tm_mode'), ('named', 'data0'), ('named', 'level'), ('named', 'map'), ('named', 'dtm'), ('named', 'zoom_level'), ('named', 'zoom_rate'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'auto_man'), ('named', 'mode'), ('named', 'umove'), ('named', 'fmove'), ('named', 'dmove'), ('named', 'bmove'), ('named', 'winnum'), ('named', 'rand'), ('named', 'size'), ('named', 'an_frn'), ('named', 'an_itv'), ('named', 'river'), ('named', 'road'), ('named', 'city'), ('named', 'gis_auto'), ('named', 'stnname'), ('named', 'ctrl'), ('named', 'dataDtlCd'), ('named', 'data1'), ('named', 'data2'), ('named', 'data3'), ('named', 'overlay'), ('named', 'color'), ('named', 'effect'), ('named', 'height'), ('named', 'qpf'), ('named', 'ef'), ('named', 'eva'), ('named', 'option'), ('named', 'legend'), ('named', 'acc'), ('named', 'sms'), ('named', 'STARTX'), ('named', 'STARTY'), ('named', 'ENDX'), ('named', 'ENDY'), ('named', 'ZOOMLVL'), ('named', 'selWs'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'tm_ed'), ('named', 'tm2')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_nph_rdr_obs_ta_h_imgp',
        title='4. (그래픽) 레이더 합성영상 조회(배경지도 없음) / 4.3 레이더-빙결고도',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ03/cgi/rdr/nph-rdr_obs_taH_imgp',
        parameters=('PROJ', 'cmp', 'obs', 'qcd', 'grid', 'itv', 'tm_mode', 'data0', 'level', 'map', 'dtm', 'zoom_level', 'zoom_rate', 'zoom_x', 'zoom_y', 'auto_man', 'mode', 'umove', 'fmove', 'dmove', 'bmove', 'winnum', 'rand', 'size', 'an_frn', 'an_itv', 'river', 'road', 'city', 'gis_auto', 'stnname', 'ctrl', 'dataDtlCd', 'data1', 'data2', 'data3', 'overlay', 'color', 'effect', 'height', 'qpf', 'ef', 'eva', 'option', 'legend', 'acc', 'sms', 'STARTX', 'STARTY', 'ENDX', 'ENDY', 'ZOOMLVL', 'selWs', 'tm', 'tm_st', 'tm_ed', 'tm2'),
        sample_params={'PROJ': 'LCC', 'cmp': 'SFC', 'obs': 'taH', 'qcd': 'NQC', 'grid': '2', 'itv': '10', 'tm_mode': 'm10', 'data0': 'RCM', 'level': 'C', 'map': 'R', 'dtm': 'm0', 'zoom_level': '0', 'zoom_rate': '2', 'zoom_x': '0000000', 'zoom_y': '0000000', 'auto_man': '1', 'mode': 'H', 'umove': '10', 'fmove': '2', 'dmove': '180', 'bmove': '10', 'winnum': '0', 'rand': '10', 'size': '320', 'an_frn': '1', 'an_itv': '1', 'river': 'on', 'road': 'on', 'city': 'on', 'gis_auto': 'on', 'stnname': 'on', 'ctrl': '0', 'dataDtlCd': 'rdr_rdr_taH_nqc_0', 'data1': 'r01', 'data2': 'rdr_taH_nqc', 'data3': '0', 'overlay': 'spr', 'color': 'C4', 'effect': 'N', 'height': '320', 'qpf': 'M', 'ef': '120', 'eva': '1', 'option': '1', 'legend': '1', 'acc': '180', 'sms': '1', 'STARTX': '-384032.28285233676', 'STARTY': '4878817.500765007', 'ENDX': '758967.7171476632', 'ENDY': '3778150.834098339', 'ZOOMLVL': '11', 'selWs': 'kh', 'tm': '202307201700', 'tm_st': '202307201700', 'tm_ed': '202307201700', 'tm2': '202307201700'},
        query_parts=(('named', 'PROJ'), ('named', 'cmp'), ('named', 'obs'), ('named', 'qcd'), ('named', 'grid'), ('named', 'itv'), ('named', 'tm_mode'), ('named', 'data0'), ('named', 'level'), ('named', 'map'), ('named', 'dtm'), ('named', 'zoom_level'), ('named', 'zoom_rate'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'auto_man'), ('named', 'mode'), ('named', 'umove'), ('named', 'fmove'), ('named', 'dmove'), ('named', 'bmove'), ('named', 'winnum'), ('named', 'rand'), ('named', 'size'), ('named', 'an_frn'), ('named', 'an_itv'), ('named', 'river'), ('named', 'road'), ('named', 'city'), ('named', 'gis_auto'), ('named', 'stnname'), ('named', 'ctrl'), ('named', 'dataDtlCd'), ('named', 'data1'), ('named', 'data2'), ('named', 'data3'), ('named', 'overlay'), ('named', 'color'), ('named', 'effect'), ('named', 'height'), ('named', 'qpf'), ('named', 'ef'), ('named', 'eva'), ('named', 'option'), ('named', 'legend'), ('named', 'acc'), ('named', 'sms'), ('named', 'STARTX'), ('named', 'STARTY'), ('named', 'ENDX'), ('named', 'ENDY'), ('named', 'ZOOMLVL'), ('named', 'selWs'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'tm_ed'), ('named', 'tm2')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_nph_qpf_ana_imgp',
        title='4. (그래픽) 레이더 합성영상 조회(배경지도 없음) / 4.4 레이더-1H예측',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        path='/api/typ03/cgi/rdr/nph-qpf_ana_imgp',
        parameters=('PROJ', 'cmp', 'obs', 'qcd', 'grid', 'itv', 'tm_mode', 'data0', 'level', 'map', 'dtm', 'zoom_level', 'zoom_rate', 'zoom_x', 'zoom_y', 'auto_man', 'mode', 'umove', 'fmove', 'dmove', 'bmove', 'winnum', 'rand', 'size', 'an_frn', 'an_itv', 'river', 'road', 'city', 'gis_auto', 'stnname', 'ctrl', 'dataDtlCd', 'data1', 'data2', 'data3', 'overlay', 'color', 'effect', 'height', 'qpf', 'ef', 'eva', 'option', 'STARTX', 'STARTY', 'ENDX', 'ENDY', 'ZOOMLVL', 'selWs', 'tm', 'tm_st', 'tm_ed', 'tm2'),
        sample_params={'PROJ': 'LCC', 'cmp': 'HSR', 'obs': 'qpf', 'qcd': 'EXT', 'grid': '2', 'itv': '10', 'tm_mode': 'm10', 'data0': 'RCM', 'level': 'C', 'map': 'R', 'dtm': 'm0', 'zoom_level': '0', 'zoom_rate': '2', 'zoom_x': '0000000', 'zoom_y': '0000000', 'auto_man': '1', 'mode': 'H', 'umove': '10', 'fmove': '2', 'dmove': '180', 'bmove': '10', 'winnum': '0', 'rand': '10', 'size': '320', 'an_frn': '1', 'an_itv': '1', 'river': 'on', 'road': 'on', 'city': 'on', 'gis_auto': 'on', 'stnname': 'on', 'ctrl': '0', 'dataDtlCd': 'rdr_rdr_qpf_ana1_0', 'data1': 'r01', 'data2': 'rdr_qpf_ana1', 'data3': '0', 'overlay': 'spr', 'color': 'C4', 'effect': 'N', 'height': '320', 'qpf': 'M', 'ef': '60', 'eva': '1', 'option': '1', 'STARTX': '-384032.28285233676', 'STARTY': '4878817.500765007', 'ENDX': '758967.7171476632', 'ENDY': '3778150.834098339', 'ZOOMLVL': '11', 'selWs': 'kh', 'tm': '202307201700', 'tm_st': '202307201700', 'tm_ed': '202307201700', 'tm2': '202307201700'},
        query_parts=(('named', 'PROJ'), ('named', 'cmp'), ('named', 'obs'), ('named', 'qcd'), ('named', 'grid'), ('named', 'itv'), ('named', 'tm_mode'), ('named', 'data0'), ('named', 'level'), ('named', 'map'), ('named', 'dtm'), ('named', 'zoom_level'), ('named', 'zoom_rate'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'auto_man'), ('named', 'mode'), ('named', 'umove'), ('named', 'fmove'), ('named', 'dmove'), ('named', 'bmove'), ('named', 'winnum'), ('named', 'rand'), ('named', 'size'), ('named', 'an_frn'), ('named', 'an_itv'), ('named', 'river'), ('named', 'road'), ('named', 'city'), ('named', 'gis_auto'), ('named', 'stnname'), ('named', 'ctrl'), ('named', 'dataDtlCd'), ('named', 'data1'), ('named', 'data2'), ('named', 'data3'), ('named', 'overlay'), ('named', 'color'), ('named', 'effect'), ('named', 'height'), ('named', 'qpf'), ('named', 'ef'), ('named', 'eva'), ('named', 'option'), ('named', 'STARTX'), ('named', 'STARTY'), ('named', 'ENDX'), ('named', 'ENDY'), ('named', 'ZOOMLVL'), ('named', 'selWs'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'tm_ed'), ('named', 'tm2')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_uf_list',
        title='1. 레이더 사이트 자료 조회 / 1.1 UF파일 목록',
        category_id=5,
        category_name='레이더',
        service_id=267,
        service_name='레이더 원시자료',
        path='/api/typ01/url/rdr_uf_list.php',
        parameters=('tm', 'dtm', 'stn', 'qcd', 'disp', 'help'),
        sample_params={'tm': '201008020920', 'dtm': '60', 'stn': 'KWK', 'qcd': '1', 'disp': '1', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'qcd'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_file_list',
        title='1. 레이더 사이트 자료 조회 / 1.2 UF파일 목록과 크기',
        category_id=5,
        category_name='레이더',
        service_id=267,
        service_name='레이더 원시자료',
        path='/api/typ01/url/rdr_file_list.php',
        parameters=('rdr', 'qcd', 'tm'),
        sample_params={'rdr': 'UF', 'qcd': '0', 'tm': '20161012'},
        query_parts=(('named', 'rdr'), ('named', 'qcd'), ('named', 'tm')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_uf_inf',
        title='1. 레이더 사이트 자료 조회 / 1.3 UF 정보',
        category_id=5,
        category_name='레이더',
        service_id=267,
        service_name='레이더 원시자료',
        path='/api/typ01/cgi-bin/url/nph-rdr_uf_inf',
        parameters=('tm', 'stn', 'qcd', 'help'),
        sample_params={'tm': '202211051520', 'stn': 'KWK', 'qcd': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'qcd'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_uf_data',
        title='1. 레이더 사이트 자료 조회 / 1.4 UF자료-sweep',
        category_id=5,
        category_name='레이더',
        service_id=267,
        service_name='레이더 원시자료',
        path='/api/typ01/cgi-bin/url/nph-rdr_uf_data',
        parameters=('tm', 'stn', 'qcd', 'vol', 'sw', 'mode', 'help'),
        sample_params={'tm': '202211051520', 'stn': 'KWK', 'qcd': '0', 'vol': '1', 'sw': '0', 'mode': 'A', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'qcd'), ('named', 'vol'), ('named', 'sw'), ('named', 'mode'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_file_down',
        title='1. 레이더 사이트 자료 조회 / 1.5 UF파일 다운로드',
        category_id=5,
        category_name='레이더',
        service_id=267,
        service_name='레이더 원시자료',
        path='/api/typ01/url/rdr_file_down.php',
        parameters=('rdr', 'stn', 'qcd', 'tm'),
        sample_params={'rdr': 'UF', 'stn': 'KWK', 'qcd': '1', 'tm': '201008020920'},
        query_parts=(('named', 'rdr'), ('named', 'stn'), ('named', 'qcd'), ('named', 'tm')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_file_down_nc',
        title='1. 레이더 사이트 자료 조회 / 1.6 NC파일 다운로드',
        category_id=5,
        category_name='레이더',
        service_id=267,
        service_name='레이더 원시자료',
        path='/api/typ01/url/rdr_file_down_nc.php',
        parameters=('rdr', 'stn', 'qcd', 'tm'),
        sample_params={'rdr': 'NC', 'stn': 'YCN', 'qcd': '2', 'tm': '202208020920'},
        query_parts=(('named', 'rdr'), ('named', 'stn'), ('named', 'qcd'), ('named', 'tm')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_site_file',
        title='2. 레이더 사이트 자료 다운로드 / 2.1 데이터 다운로드',
        category_id=5,
        category_name='레이더',
        service_id=267,
        service_name='레이더 원시자료',
        path='/api/typ04/url/rdr_site_file.php',
        parameters=('tm', 'data', 'stn'),
        sample_params={'tm': '202110010115', 'data': 'qcd', 'stn': 'KWK'},
        query_parts=(('named', 'tm'), ('named', 'data'), ('named', 'stn')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_cmp_aws_pt_data',
        title='1. 레이더 AWS 지점별 합성자료 조회 / 1.1 지점별',
        category_id=5,
        category_name='레이더',
        service_id=269,
        service_name='레이더 AWS지점별 합성자료값',
        path='/api/typ01/cgi-bin/url/nph-rdr_cmp_aws_pt_data',
        parameters=('tm1', 'tm2', 'itv', 'qcd', 'cmp', 'stn', 'help'),
        sample_params={'tm1': '202106231500', 'tm2': '202106231600', 'itv': '5', 'qcd': 'EXT', 'cmp': 'HSP', 'stn': '108', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'itv'), ('named', 'qcd'), ('named', 'cmp'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='rdr_cmp_aws_all_pt_data',
        title='1. 레이더 AWS 지점별 합성자료 조회 / 1.2 지점모두',
        category_id=5,
        category_name='레이더',
        service_id=269,
        service_name='레이더 AWS지점별 합성자료값',
        path='/api/typ01/cgi-bin/url/nph-rdr_cmp_aws_all_pt_data',
        parameters=('tm', 'qcd', 'cmp', 'help'),
        sample_params={'tm': '202107031700', 'qcd': 'EXT', 'cmp': 'HSP', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'qcd'), ('named', 'cmp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_kma_np1',
        title='1. 낙뢰 원시자료 조회 / 1.1 낙뢰관측 조회(관측기간: 1988.08.15~1998.02.07)',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_kma_np1.php',
        parameters=('tm1', 'tm2', 'help'),
        sample_params={'tm1': '199708051200', 'tm2': '199708051500', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_kma_np2',
        title='1. 낙뢰 원시자료 조회 / 1.2 낙뢰관측 조회(관측기간: 1998.2.7. ~ 2001.12.31.)',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_kma_np2.php',
        parameters=('tm1', 'tm2', 'help'),
        sample_params={'tm1': '200108071200', 'tm2': '200108071500', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_kma_np3',
        title='1. 낙뢰 원시자료 조회 / 1.3 낙뢰관측 조회(관측기간: 2002.01.01~2019.06.14)',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_kma_np3.php',
        parameters=('tm1', 'tm2', 'help'),
        sample_params={'tm1': '201001051200', 'tm2': '201001051500', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_kma_nx1',
        title='1. 낙뢰 원시자료 조회 / 1.4 낙뢰관측 조회(관측기간: 2015.04.01~)',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_kma_nx1.php',
        parameters=('tm1', 'tm2', 'help'),
        sample_params={'tm1': '201504180930', 'tm2': '201504181215', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_pnt',
        title='2. 낙뢰 탐지자료 조회 / 2.1.1 특정시간에서 전후 일정시간내',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_pnt.php',
        parameters=('tm', 'itv'),
        sample_params={'tm': '201504180900', 'itv': '30'},
        query_parts=(('named', 'tm'), ('named', 'itv')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_pnt_2',
        title='2. 낙뢰 탐지자료 조회 / 2.1.2 특정 위경도에서 반경km 이내, 지면 낙뢰만',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_pnt.php',
        parameters=('tm', 'itv', 'lon', 'lat', 'range'),
        sample_params={'tm': '201504180900', 'itv': '30', 'lon': '127', 'lat': '32', 'range': '30'},
        query_parts=(('named', 'tm'), ('named', 'itv'), ('named', 'lon'), ('named', 'lat'), ('named', 'range')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_pnt_3',
        title='2. 낙뢰 탐지자료 조회 / 2.1.3 특정 위경도에서 반경km 이내, 낙뢰+번개',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_pnt.php',
        parameters=('tm', 'itv', 'lon', 'lat', 'range', 'gc'),
        sample_params={'tm': '201504180900', 'itv': '30', 'lon': '127', 'lat': '32', 'range': '60', 'gc': 'T'},
        query_parts=(('named', 'tm'), ('named', 'itv'), ('named', 'lon'), ('named', 'lat'), ('named', 'range'), ('named', 'gc')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_stn',
        title='3. 낙뢰 관측지점별 횟수 조회',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_stn.php',
        parameters=('tp', 'tm', 'range'),
        sample_params={'tp': 'S', 'tm': '20170301', 'range': '10'},
        query_parts=(('named', 'tp'), ('named', 'tm'), ('named', 'range')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_nph_lgt_str_img',
        title='4. (그래픽) 낙뢰 분포도 조회',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ03/cgi/lgt/nph-lgt_str_img',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'obs': 'lgt_str', 'tm': '202212221025', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '60', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_nph_lgt_ana_img',
        title='4. (그래픽) 낙뢰 분포도 조회',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ03/cgi/lgt/nph-lgt_ana_img',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'obs': 'lgt_stc', 'tm': '202212221025', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '60', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_nph_lgt_dst_img',
        title='4. (그래픽) 낙뢰 분포도 조회',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ03/cgi/lgt/nph-lgt_dst_img',
        parameters=('obs', 'tm', 'val', 'stn', 'obj', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'obs': 'lgt_dst', 'tm': '202212221025', 'val': '1', 'stn': '1', 'obj': 'mq', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '30', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'val'), ('named', 'stn'), ('named', 'obj'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='lgt_admndst_cnt',
        title='5. 행정구역별 낙뢰 발생정보 조회 / 5.1 낙뢰 발생정보 조회서비스',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        path='/api/typ01/url/lgt_admndst_cnt.php',
        parameters=('admdst_dv', 'unit', 'interval', 'tm', 'disp', 'help'),
        sample_params={'admdst_dv': '', 'unit': 'mm', 'interval': '1', 'tm': '202407020000', 'disp': '1', 'help': '1'},
        query_parts=(('named', 'admdst_dv'), ('named', 'unit'), ('named', 'interval'), ('named', 'tm'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wethr_basic_info_service_get_radar_obs_stn',
        title='1. 레이더 관측지점 정보 조회 / 1.1 레이더관측지점정보조회',
        category_id=5,
        category_name='레이더',
        service_id=320,
        service_name='레이더 지점정보',
        path='/api/typ02/openApi/WethrBasicInfoService/getRadarObsStn',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '50', 'dataType': 'XML'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='nr016_fd_data',
        title='1. 천리안 2A호 기본관측자료 조회 / 1.1 데이터 다운로드',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE1B/NR016/FD/data',
        parameters=('date',),
        sample_params={'date': '202210272350'},
        query_parts=(('named', 'date'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sw038_tp_data_list',
        title='1. 천리안 2A호 기본관측자료 조회 / 1.2 데이터 목록 조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE1B/SW038/TP/dataList',
        parameters=('sDate', 'eDate'),
        sample_params={'sDate': '202210272350', 'eDate': '202210272350'},
        query_parts=(('named', 'sDate'), ('named', 'eDate')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vi004_ea_image',
        title='1. 천리안 2A호 기본관측자료 조회 / 1.3 이미지 다운로드',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE1B/VI004/EA/image',
        parameters=('date',),
        sample_params={'date': '202210272350'},
        query_parts=(('named', 'date'),),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='vi005_fd_image_list',
        title='1. 천리안 2A호 기본관측자료 조회 / 1.4 이미지 목록 조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE1B/VI005/FD/imageList',
        parameters=('sDate', 'eDate'),
        sample_params={'sDate': '202210272350', 'eDate': '202210272350'},
        query_parts=(('named', 'sDate'), ('named', 'eDate')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ci_ela_data',
        title='2. 천리안 2A호 기상산출물 조회 / 2.1 데이터 다운로드',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE2/CI/ELA/data',
        parameters=('date',),
        sample_params={'date': '202210272350'},
        query_parts=(('named', 'date'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='so2_d_ko_data_list',
        title='2. 천리안 2A호 기상산출물 조회 / 2.2 데이터 목록 조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE2/SO2D/KO/dataList',
        parameters=('sDate', 'eDate'),
        sample_params={'sDate': '202210272350', 'eDate': '202210272350'},
        query_parts=(('named', 'sDate'), ('named', 'eDate')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cld_ea_image',
        title='2. 천리안 2A호 기상산출물 조회 / 2.3 이미지 다운로드',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE2/CLD/EA/image',
        parameters=('date',),
        sample_params={'date': '202210272350'},
        query_parts=(('named', 'date'),),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='rr_ea_image_list',
        title='2. 천리안 2A호 기상산출물 조회 / 2.4 이미지 목록 조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE2/RR/EA/imageList',
        parameters=('sDate', 'eDate'),
        sample_params={'sDate': '202210272350', 'eDate': '202210272350'},
        query_parts=(('named', 'sDate'), ('named', 'eDate')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='pd_e_1_m_na_data',
        title='3. 천리안 2A호 우주기상정보 조회 / 3.1 데이터 다운로드',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LV1/PD-E-1M/NA/data',
        parameters=('date',),
        sample_params={'date': '202210272350'},
        query_parts=(('named', 'date'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='pd_e_1_m_na_data_list',
        title='3. 천리안 2A호 우주기상정보 조회 / 3.2 데이터 목록 조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LV1/PD-E-1M/NA/dataList',
        parameters=('sDate', 'eDate'),
        sample_params={'sDate': '202210272350', 'eDate': '202210272350'},
        query_parts=(('named', 'sDate'), ('named', 'eDate')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_nph_sat_ana_txt',
        title='4. 천리안 2A호 산불 관련(산불탐지, 산불위험도) 자료 조회 / 4.1 텍스트',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ01/cgi-bin/sat/nph-sat_ana_txt',
        parameters=('tm', 'obs', 'help'),
        sample_params={'tm': '202203140900', 'obs': 'fr', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'obs'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_nph_sat_ana_img',
        title='4. 천리안 2A호 산불 관련(산불탐지, 산불위험도) 자료 조회 / 4.2 이미지',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ01/cgi-bin/sat/nph-sat_ana_img',
        parameters=('obs', 'tm', 'size', 'sat', 'map', 'xp', 'yp', 'zoom', 'scn'),
        sample_params={'obs': 'fr', 'tm': '202203140900', 'size': '600', 'sat': 'G', 'map': 'H1', 'xp': '-9999', 'yp': '-9999', 'zoom': '1.3', 'scn': 'ko'},
        query_parts=(('named', 'obs'), ('named', 'tm'), ('named', 'size'), ('named', 'sat'), ('named', 'map'), ('named', 'xp'), ('named', 'yp'), ('named', 'zoom'), ('named', 'scn')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_file_down2',
        title='4. 천리안 2A호 산불 관련(산불탐지, 산불위험도) 자료 조회 / 4.3.1 이진 파일 다운로드(NetCDF)',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ01/url/sat_file_down2.php',
        parameters=('lvl', 'dat', 'are', 'tm', 'typ'),
        sample_params={'lvl': 'l2', 'dat': 'ff', 'are': 'ko', 'tm': '202101151000', 'typ': 'bin'},
        query_parts=(('named', 'lvl'), ('named', 'dat'), ('named', 'are'), ('named', 'tm'), ('named', 'typ')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_file_list',
        title='5. 천리안 2호 위성 데이터 파일 목록 조회 / 5.1 천리안 2A호 목록',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ01/url/sat_file_list.php',
        parameters=('sat', 'vars', 'area', 'fmt', 'tm', 'size', 'filter'),
        sample_params={'sat': 'GK2A', 'vars': 'L1B', 'area': 'EA', 'fmt': 'bin', 'tm': '20210815', 'size': 'Y', 'filter': 'nc'},
        query_parts=(('named', 'sat'), ('named', 'vars'), ('named', 'area'), ('named', 'fmt'), ('named', 'tm'), ('named', 'size'), ('named', 'filter')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_file_down2_2',
        title='6. 천리안2A 이진 파일 다운로드 / 6.1.1 천리안2A 기본관측자료 이진 파일(NetCDF) 내려받기',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ01/url/sat_file_down2.php',
        parameters=('typ', 'lvl', 'are', 'chn', 'tm'),
        sample_params={'typ': 'bin', 'lvl': 'l1b', 'are': 'ea', 'chn': 'vi004', 'tm': '202101151000'},
        query_parts=(('named', 'typ'), ('named', 'lvl'), ('named', 'are'), ('named', 'chn'), ('named', 'tm')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_file_down2_3',
        title='6. 천리안2A 이진 파일 다운로드 / 6.1.2 천리안2A 기상산출물 이진 파일(NetCDF) 내려받기',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ01/url/sat_file_down2.php',
        parameters=('typ', 'lvl', 'are', 'dat', 'tm'),
        sample_params={'typ': 'bin', 'lvl': 'l2', 'are': 'ko', 'dat': 'adps', 'tm': '202301151000'},
        query_parts=(('named', 'typ'), ('named', 'lvl'), ('named', 'are'), ('named', 'dat'), ('named', 'tm')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2acla_area',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.1 천리안위성2A호 구름분석 행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2aclaArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'ca', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2adcoew_area',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.2 천리안위성2A호 주간구름산출물 행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2adcoewArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'cer', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2afog_area',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.3 천리안위성2A호 안개 행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2afogArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'fog', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2aapps_area',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.4 천리안위성2A호 에어로졸 산출물 행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2aappsArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'aep', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2acld_area',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.5 천리안위성2A호 구름탐지 행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2acldArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'cld', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2acla_all',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.6 천리안위성2A호 구름분석 한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2aclaAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'ca'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2adcoew_all',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.7 천리안위성2A호 주간구름 산출물 한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2adcoewAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'cer'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2afog_all',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.8 천리안위성2A호 안개 한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2afogAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'fog'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2aapps_all',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.9 천리안위성2A호 에어로졸 산출물 한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2aappsAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '202011290000', 'resultType': 'aep'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='cloud_satlit_info_service_get_gk2acld_all',
        title='7. 위성자료 기상산출물 경량화 조회 / 7.10 천리안위성2A호 구름탐지 한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/CloudSatlitInfoService/getGk2acldAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'resultType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'xml', 'dateTime': '202011290000', 'resultType': 'cld'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'resultType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_ir_all',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.1 천리안위성2A호적외한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aIrAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '087', 'unitType': 'R'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_nr_all',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.2 천리안위성2A호근적외한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aNrAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '013', 'unitType': 'R'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_sw_all',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.3 천리안위성2A호단파적외한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aSwAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '038', 'unitType': 'R'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_vi_all',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.4 천리안위성2A호가시한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aViAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '004', 'unitType': 'R'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_wv_all',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.5 천리안위성2A호수증기한반도조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aWvAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '063', 'unitType': 'lat'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_ir_area',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.6 천리안위성2A호적외행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aIrArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '087', 'unitType': 'R', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_nr_area',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.7 천리안위성2A호근적외행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aNrArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '016', 'unitType': 'R', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_sw_area',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.8 천리안위성2A호단파적외행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aSwArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '038', 'unitType': 'R', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_vi_area',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.9 천리안위성2A호가시행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aViArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '004', 'unitType': 'R', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_satlit_info_service_get_gk2a_wv_area',
        title='8. 위성자료 기본 관측자료 경량화 조회 / 8.10 천리안위성2A호수증기행정구역조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ02/openApi/WthrSatlitInfoService/getGk2aWvArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'dateTime', 'waveType', 'unitType', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'dateTime': '201911120300', 'waveType': '063', 'unitType': 'R', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'dateTime'), ('named', 'waveType'), ('named', 'unitType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_nph_gk2a_img',
        title='9. (그래픽) 천리안 2A 분포도',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ03/cgi/sat/nph-gk2a_img',
        parameters=('tm', 'obs', 'map', 'grid', 'legend', 'size', 'itv', 'zoom_level', 'zoom_x', 'zoom_y', 'gov'),
        sample_params={'tm': '202212221045', 'obs': 'ir105', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'itv': '5', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'gov': ''},
        query_parts=(('named', 'tm'), ('named', 'obs'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'itv'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'gov')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_nph_gk2a_imgp',
        title='10. (그래픽) 천리안 2A호 분포도 조회(배경지도 없음) / 10.1 천리안2A(IR2',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ03/cgi/sat/nph-gk2a_imgp',
        parameters=('PROJ', 'cmp', 'obs', 'qcd', 'grid', 'itv', 'tm_mode', 'data0', 'level', 'map', 'dtm', 'zoom_level', 'zoom_rate', 'zoom_x', 'zoom_y', 'auto_man', 'mode', 'umove', 'fmove', 'dmove', 'bmove', 'winnum', 'rand', 'size', 'an_frn', 'an_itv', 'river', 'road', 'city', 'gis_auto', 'stnname', 'ctrl', 'dataDtlCd', 'data1', 'data2', 'data3', 'overlay', 'color', 'effect', 'height', 'qpf', 'ef', 'band1', 'legend', 'scn', 'STARTX', 'STARTY', 'ENDX', 'ENDY', 'ZOOMLVL', 'selWs', 'tm', 'tm_st', 'tm_ed', 'tm2'),
        sample_params={'PROJ': 'LCC', 'cmp': 'SAT', 'obs': 'ir123', 'qcd': 'NQC', 'grid': '2', 'itv': '10', 'tm_mode': 'm10', 'data0': 'RCM', 'level': 'C', 'map': 'R', 'dtm': 'm0', 'zoom_level': '0', 'zoom_rate': '2', 'zoom_x': '0000000', 'zoom_y': '0000000', 'auto_man': 'a', 'mode': 'H', 'umove': '10', 'fmove': '2', 'dmove': '180', 'bmove': '10', 'winnum': '0', 'rand': '10', 'size': '320', 'an_frn': '1', 'an_itv': '1', 'river': 'on', 'road': 'on', 'city': 'on', 'gis_auto': 'on', 'stnname': 'on', 'ctrl': '0', 'dataDtlCd': 'rdr_rdr_sat_ir123_0', 'data1': 'r01', 'data2': 'rdr_sat_ir123', 'data3': '0', 'overlay': 'spr', 'color': 'C4', 'effect': 'N', 'height': '320', 'qpf': 'M', 'ef': '', 'band1': 'ir123', 'legend': '1', 'scn': 'ea', 'STARTX': '-384032.28285233676', 'STARTY': '4878817.500765007', 'ENDX': '758967.7171476632', 'ENDY': '3778150.834098339', 'ZOOMLVL': '11', 'selWs': 'kh', 'tm': '202307201700', 'tm_st': '202307201700', 'tm_ed': '202307201700', 'tm2': '202307201700'},
        query_parts=(('named', 'PROJ'), ('named', 'cmp'), ('named', 'obs'), ('named', 'qcd'), ('named', 'grid'), ('named', 'itv'), ('named', 'tm_mode'), ('named', 'data0'), ('named', 'level'), ('named', 'map'), ('named', 'dtm'), ('named', 'zoom_level'), ('named', 'zoom_rate'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'auto_man'), ('named', 'mode'), ('named', 'umove'), ('named', 'fmove'), ('named', 'dmove'), ('named', 'bmove'), ('named', 'winnum'), ('named', 'rand'), ('named', 'size'), ('named', 'an_frn'), ('named', 'an_itv'), ('named', 'river'), ('named', 'road'), ('named', 'city'), ('named', 'gis_auto'), ('named', 'stnname'), ('named', 'ctrl'), ('named', 'dataDtlCd'), ('named', 'data1'), ('named', 'data2'), ('named', 'data3'), ('named', 'overlay'), ('named', 'color'), ('named', 'effect'), ('named', 'height'), ('named', 'qpf'), ('named', 'ef'), ('named', 'band1'), ('named', 'legend'), ('named', 'scn'), ('named', 'STARTX'), ('named', 'STARTY'), ('named', 'ENDX'), ('named', 'ENDY'), ('named', 'ZOOMLVL'), ('named', 'selWs'), ('named', 'tm'), ('named', 'tm_st'), ('named', 'tm_ed'), ('named', 'tm2')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gk2a_latlon_api',
        title='11. 천리안 2A호 격자데이터 위경도 조회 / 11.1 천리안 2A호 격자데이터 위경도 조회',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ01/cgi-bin/url/nph-gk2a_latlon_api',
        parameters=('area', 'grid', 'latlon', 'disp'),
        sample_params={'area': 'KO', 'grid': '2', 'latlon': 'lon', 'disp': 'A'},
        query_parts=(('named', 'area'), ('named', 'grid'), ('named', 'latlon'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gk2a_latlon_file_down',
        title='11. 천리안 2A호 격자데이터 위경도 조회 / 11.2 천리안2A호 격자데이터 위경도 파일(NetCDF) 다운로드',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ01/url/gk2a_latlon_file_down.php',
        parameters=('area', 'grid'),
        sample_params={'area': 'KO', 'grid': '2'},
        query_parts=(('named', 'area'), ('named', 'grid')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vi004_ea_data',
        title='천리안 2A호 기본관측자료 조회 / /api/GK2A/LE1B/*/*/data',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE1B/VI004/EA/data',
        parameters=('date',),
        sample_params={'date': '202210272350'},
        query_parts=(('named', 'date'),),
        response_kind='file',
        source='generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='vi004_ea_data_list',
        title='천리안 2A호 기본관측자료 조회 / /api/GK2A/LE1B/*/*/dataList',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE1B/VI004/EA/dataList',
        parameters=('sDate', 'eDate'),
        sample_params={'sDate': '202210272350', 'eDate': '202210272350'},
        query_parts=(('named', 'sDate'), ('named', 'eDate')),
        response_kind='structured',
        source='generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='vi004_ea_image_list',
        title='천리안 2A호 기본관측자료 조회 / /api/GK2A/LE1B/*/*/imageList',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        path='/api/typ05/api/GK2A/LE1B/VI004/EA/imageList',
        parameters=('sDate', 'eDate'),
        sample_params={'sDate': '202210272350', 'eDate': '202210272350'},
        query_parts=(('named', 'sDate'), ('named', 'eDate')),
        response_kind='structured',
        source='generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='sat_file_list_2',
        title='1. 천리안 1호 위성 데이터 파일 목록 조회 / 1.1 천리안 1호 목록',
        category_id=6,
        category_name='위성',
        service_id=270,
        service_name='천리안 1호',
        path='/api/typ01/url/sat_file_list.php',
        parameters=('sat', 'fmt', 'tm'),
        sample_params={'sat': 'COMS', 'fmt': 'bin', 'tm': '20200115'},
        query_parts=(('named', 'sat'), ('named', 'fmt'), ('named', 'tm')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='sat_data',
        title='2. 천리안 이진자료 조회 / 2.1 천리안',
        category_id=6,
        category_name='위성',
        service_id=270,
        service_name='천리안 1호',
        path='/api/typ01/cgi-bin/url/nph-sat_data',
        parameters=('sat', 'chn', 'tm', 'help'),
        sample_params={'sat': 'COMS', 'chn': 'ir1', 'tm': '201902191030', 'help': '1'},
        query_parts=(('named', 'sat'), ('named', 'chn'), ('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='coms_pnt',
        title='3. 천리안 지점별 채널값 자료 조회 / 3.1 1개 위치, 1개 채널',
        category_id=6,
        category_name='위성',
        service_id=270,
        service_name='천리안 1호',
        path='/api/typ01/cgi-bin/url/nph-coms_pnt',
        parameters=('tm1', 'tm2', 'obs', 'lon', 'lat', 'help'),
        sample_params={'tm1': '201902190900', 'tm2': '201902191300', 'obs': 'ir1', 'lon': '127.52', 'lat': '38.34', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'obs'), ('named', 'lon'), ('named', 'lat'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='coms_pnt_vars',
        title='3. 천리안 지점별 채널값 자료 조회 / 3.2 1개 위치, 모든 채널, 시간이 걸림',
        category_id=6,
        category_name='위성',
        service_id=270,
        service_name='천리안 1호',
        path='/api/typ01/url/coms_pnt_vars.php',
        parameters=('tm1', 'tm2', 'lon', 'lat', 'help'),
        sample_params={'tm1': '201902190900', 'tm2': '201902191300', 'lon': '127.52', 'lat': '38.34', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lon'), ('named', 'lat'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='coms_stns',
        title='3. 천리안 지점별 채널값 자료 조회 / 3.3 여러 지점, 1개 채널',
        category_id=6,
        category_name='위성',
        service_id=270,
        service_name='천리안 1호',
        path='/api/typ01/cgi-bin/url/nph-coms_stns',
        parameters=('tm1', 'tm2', 'obs', 'stn', 'help'),
        sample_params={'tm1': '201902190900', 'tm2': '201902191300', 'obs': 'ir1', 'stn': '108,133', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'obs'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='coms_stns_vars',
        title='3. 천리안 지점별 채널값 자료 조회 / 3.4 여러 지점, 모든 채널, 시간이 걸림',
        category_id=6,
        category_name='위성',
        service_id=270,
        service_name='천리안 1호',
        path='/api/typ01/url/coms_stns_vars.php',
        parameters=('tm1', 'tm2', 'stn', 'help'),
        sample_params={'tm1': '201902190900', 'tm2': '201902191300', 'stn': '108,95', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='coms_stn_ca',
        title='4. 천리안 기상관측지점별 운량자료 조회',
        category_id=6,
        category_name='위성',
        service_id=270,
        service_name='천리안 1호',
        path='/api/typ01/cgi-bin/url/nph-coms_stn_ca',
        parameters=('tm', 'range', 'help'),
        sample_params={'tm': '201905181200', 'range': '60', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'range'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sat_coms_obs_file',
        title='5. 천리안 1호 기본 관측자료 조회 / 5.1.1 적외',
        category_id=6,
        category_name='위성',
        service_id=270,
        service_name='천리안 1호',
        path='/api/typ04/url/sat_coms_obs_file.php',
        parameters=('tm', 'ch', 'map'),
        sample_params={'tm': '202003010115', 'ch': 'ir1', 'map': 'ko'},
        query_parts=(('named', 'tm'), ('named', 'ch'), ('named', 'map')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_now',
        title='1. 지진정보(최근의 지진정보) 조회',
        category_id=7,
        category_name='지진/화산',
        service_id=273,
        service_name='국내·외 지진정보',
        path='/api/typ01/url/eqk_now.php',
        parameters=('tm', 'disp', 'help'),
        sample_params={'tm': '201311231215', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_list',
        title='2. 지진목록(임의기간의 지진정보) 조회',
        category_id=7,
        category_name='지진/화산',
        service_id=273,
        service_name='국내·외 지진정보',
        path='/api/typ01/url/eqk_list.php',
        parameters=('tm1', 'tm2', 'disp', 'help'),
        sample_params={'tm1': '201211231215', 'tm2': '201311231215', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_info_service_get_eqk_msg_list',
        title='3. 지진통보문 조회 / 3.1 지진통보문 목록조회',
        category_id=7,
        category_name='지진/화산',
        service_id=273,
        service_name='국내·외 지진정보',
        path='/api/typ02/openApi/EqkInfoService/getEqkMsgList',
        parameters=('pageNo', 'numOfRows', 'dataType', 'fromTmFc', 'toTmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'fromTmFc': '20171101', 'toTmFc': '20171129'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'fromTmFc'), ('named', 'toTmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_info_service_get_eqk_msg',
        title='3. 지진통보문 조회 / 3.2 지진통보문조회',
        category_id=7,
        category_name='지진/화산',
        service_id=273,
        service_name='국내·외 지진정보',
        path='/api/typ02/openApi/EqkInfoService/getEqkMsg',
        parameters=('pageNo', 'numOfRows', 'dataType', 'fromTmFc', 'toTmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'fromTmFc': '20171101', 'toTmFc': '20171129'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'fromTmFc'), ('named', 'toTmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_url_new_noti_eqk',
        title='4. 국내·외 지진정보 조회 / 4.1.1 최근 발표 정보·속보(마지막 발표된 지진정보)',
        category_id=7,
        category_name='지진/화산',
        service_id=273,
        service_name='국내·외 지진정보',
        path='/api/typ09/url/eqk/urlNewNotiEqk.do',
        parameters=('orderTy', 'orderCm'),
        sample_params={'orderTy': 'xml', 'orderCm': 'L'},
        query_parts=(('named', 'orderTy'), ('named', 'orderCm')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_url_new_noti_eqk_2',
        title='4. 국내·외 지진정보 조회 / 4.1.2 기간별 조건별 조회',
        category_id=7,
        category_name='지진/화산',
        service_id=273,
        service_name='국내·외 지진정보',
        path='/api/typ09/url/eqk/urlNewNotiEqk.do',
        parameters=('orderTy', 'frDate', 'laDate', 'msgCode', 'cntDiv', 'arDiv', 'eqArCd', 'nkDiv'),
        sample_params={'orderTy': 'xml', 'frDate': '20190101', 'laDate': '20211019', 'msgCode': '102,212', 'cntDiv': 'Y', 'arDiv': 'A', 'eqArCd': 'A14', 'nkDiv': 'N'},
        query_parts=(('named', 'orderTy'), ('named', 'frDate'), ('named', 'laDate'), ('named', 'msgCode'), ('named', 'cntDiv'), ('named', 'arDiv'), ('named', 'eqArCd'), ('named', 'nkDiv')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_url_sec_eqk_list',
        title='5. 경주, 포항 지진 조회 / 5.1.1 경주지역 지진정보',
        category_id=7,
        category_name='지진/화산',
        service_id=273,
        service_name='국내·외 지진정보',
        path='/api/typ09/url/eqk/urlSecEqkList.do',
        parameters=('orderTy', 'mTeqId', 'frDate', 'laDate', 'afDiv', 'frMagMl', 'laMagMl', 'type'),
        sample_params={'orderTy': 'xml', 'mTeqId': '2016000291', 'frDate': '20160912', 'laDate': '20211020', 'afDiv': 'F,A', 'frMagMl': '0', 'laMagMl': '8', 'type': 'raw'},
        query_parts=(('named', 'orderTy'), ('named', 'mTeqId'), ('named', 'frDate'), ('named', 'laDate'), ('named', 'afDiv'), ('named', 'frMagMl'), ('named', 'laMagMl'), ('named', 'type')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='tsnm_url_tsnm_list',
        title='1. 지진해일정보 조회 / 1.1.1 최근 발표 정보(마지막 발표된 지진해일정보)',
        category_id=7,
        category_name='지진/화산',
        service_id=274,
        service_name='지진해일정보',
        path='/api/typ09/url/tsnm/urlTsnmList.do',
        parameters=('orderTy', 'orderCm'),
        sample_params={'orderTy': 'xml', 'orderCm': 'L'},
        query_parts=(('named', 'orderTy'), ('named', 'orderCm')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='tsnm_url_tsnm_list_2',
        title='1. 지진해일정보 조회 / 1.1.2 지진해일 기간별 조회',
        category_id=7,
        category_name='지진/화산',
        service_id=274,
        service_name='지진해일정보',
        path='/api/typ09/url/tsnm/urlTsnmList.do',
        parameters=('orderTy', 'frDate', 'laDate'),
        sample_params={'orderTy': 'xml', 'frDate': '20190101', 'laDate': '20211020'},
        query_parts=(('named', 'orderTy'), ('named', 'frDate'), ('named', 'laDate')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_info_service_get_tsunami_msg_list',
        title='2. 지진해일통보문 조회 / 2.1 지진해일통보문 목록조회',
        category_id=7,
        category_name='지진/화산',
        service_id=274,
        service_name='지진해일정보',
        path='/api/typ02/openApi/EqkInfoService/getTsunamiMsgList',
        parameters=('pageNo', 'numOfRows', 'dataType', 'fromTmFc', 'toTmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'fromTmFc': '20081125', 'toTmFc': '20151013'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'fromTmFc'), ('named', 'toTmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='eqk_info_service_get_tsunami_msg',
        title='2. 지진해일통보문 조회 / 2.2 지진해일통보문조회',
        category_id=7,
        category_name='지진/화산',
        service_id=274,
        service_name='지진해일정보',
        path='/api/typ02/openApi/EqkInfoService/getTsunamiMsg',
        parameters=('pageNo', 'numOfRows', 'dataType', 'fromTmFc', 'toTmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'fromTmFc': '20081125', 'toTmFc': '20151013'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'fromTmFc'), ('named', 'toTmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='volc_select_volc_info_list',
        title='1. 국내·외 화산정보 조회 / 1.1.1 최근 발표 정보(마지막 발표된 화산정보)',
        category_id=7,
        category_name='지진/화산',
        service_id=275,
        service_name='화산정보',
        path='/api/typ09/url/volc/selectVolcInfoList.do',
        parameters=('orderTy', 'orderCm'),
        sample_params={'orderTy': 'xml', 'orderCm': 'L'},
        query_parts=(('named', 'orderTy'), ('named', 'orderCm')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='volc_select_volc_info_list_2',
        title='1. 국내·외 화산정보 조회 / 1.1.2 화산정보 기간별 조회',
        category_id=7,
        category_name='지진/화산',
        service_id=275,
        service_name='화산정보',
        path='/api/typ09/url/volc/selectVolcInfoList.do',
        parameters=('orderTy', 'frDate', 'laDate'),
        sample_params={'orderTy': 'xml', 'frDate': '20190101', 'laDate': '20211020'},
        query_parts=(('named', 'orderTy'), ('named', 'frDate'), ('named', 'laDate')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='typ_lst',
        title='1. 태풍정보(기상청 발표) 조회 / 1.1 태풍목록',
        category_id=8,
        category_name='태풍',
        service_id=276,
        service_name='태풍정보',
        path='/api/typ01/url/typ_lst.php',
        parameters=('YY', 'disp', 'help'),
        sample_params={'YY': '2012', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'YY'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='typ_data',
        title='1. 태풍정보(기상청 발표) 조회 / 1.2 태풍정보+예측',
        category_id=8,
        category_name='태풍',
        service_id=276,
        service_name='태풍정보',
        path='/api/typ01/url/typ_data.php',
        parameters=('YY', 'typ', 'seq', 'mode', 'disp', 'help'),
        sample_params={'YY': '2011', 'typ': '9', 'seq': '8', 'mode': '1', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'YY'), ('named', 'typ'), ('named', 'seq'), ('named', 'mode'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='typ_now',
        title='1. 태풍정보(기상청 발표) 조회 / 1.3 태풍정보+예측(시점기준)',
        category_id=8,
        category_name='태풍',
        service_id=276,
        service_name='태풍정보',
        path='/api/typ01/url/typ_now.php',
        parameters=('tm', 'mode', 'disp', 'help'),
        sample_params={'tm': '201108070100', 'mode': '1', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'mode'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_typhoon_list',
        title='2. 우리나라에 영향을 미친 태풍 조회 / 2.1 우리나라에 영향을 미친 태풍조회',
        category_id=8,
        category_name='태풍',
        service_id=276,
        service_name='태풍정보',
        path='/api/typ02/openApi/SfcYearlyInfoService/getTyphoonList',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='td_lst',
        title='1. 열대성저기압정보(기상청 발표) 조회 / 1.1 TD목록',
        category_id=8,
        category_name='태풍',
        service_id=277,
        service_name='태풍정보(TD)',
        path='/api/typ01/url/td_lst.php',
        parameters=('YY', 'disp', 'help'),
        sample_params={'YY': '2012', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'YY'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='td_data',
        title='1. 열대성저기압정보(기상청 발표) 조회 / 1.2 TD정보+예측',
        category_id=8,
        category_name='태풍',
        service_id=277,
        service_name='태풍정보(TD)',
        path='/api/typ01/url/td_data.php',
        parameters=('YY', 'td', 'seq', 'mode', 'disp', 'help'),
        sample_params={'YY': '2012', 'td': '11', 'seq': '8', 'mode': '1', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'YY'), ('named', 'td'), ('named', 'seq'), ('named', 'mode'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='td_now',
        title='1. 열대성저기압정보(기상청 발표) 조회 / 1.3 TD정보+예측(시점기준)',
        category_id=8,
        category_name='태풍',
        service_id=277,
        service_name='태풍정보(TD)',
        path='/api/typ01/url/td_now.php',
        parameters=('tm', 'mode', 'disp', 'help'),
        sample_params={'tm': '201206261500', 'mode': '1', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'mode'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='typ_besttrack',
        title='1. 베스트트랙 조회 / 1.1 태풍 베스트트랙',
        category_id=8,
        category_name='태풍',
        service_id=1000,
        service_name='태풍 베스트트랙',
        path='/api/typ01/url/typ_besttrack.php',
        parameters=('year', 'grade', 'tcid', 'help'),
        sample_params={'year': '2022', 'grade': 'TY', 'tcid': '2201', 'help': '1'},
        query_parts=(('named', 'year'), ('named', 'grade'), ('named', 'tcid'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_vars_down',
        title='1. 수치모델 경량화 다운로드(예측시간+변수+고도별) / 1.1.1 UM모델 다운로드',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/url/nwp_vars_down.php',
        parameters=('nwp', 'sub', 'vars', 'pres', 'tmfc', 'ef', 'dataType'),
        sample_params={'nwp': 'g128', 'sub': 'pres', 'vars': 'tmpr', 'pres': '850', 'tmfc': '2021081012', 'ef': '24', 'dataType': 'TEXT'},
        query_parts=(('named', 'nwp'), ('named', 'sub'), ('named', 'vars'), ('named', 'pres'), ('named', 'tmfc'), ('named', 'ef'), ('named', 'dataType')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='kim_grib_xy_txt1',
        title='2. 한국형수치예보모델(KIM) 자료 조회 / 2.1.1 해당 고도의 2차원 단일면 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_grib_xy_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'level', 'tmfc', 'hf', 'disp'),
        sample_params={'group': 'KIMR', 'nwp': 'r030', 'data': 'U', 'varn': '2002', 'level': '0', 'tmfc': '2026030100', 'hf': '0', 'disp': 'A'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'level'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_grib_xz_txt1',
        title='2. 한국형수치예보모델(KIM) 자료 조회 / 2.2.1 단면도',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_grib_xz_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'lvl_lst', 'tmfc', 'hf', 'lon1', 'lat1', 'lon2', 'lat2', 'disp'),
        sample_params={'group': 'KIML', 'nwp': 'l010', 'data': 'P', 'varn': '3005', 'lvl_lst': '', 'tmfc': '2026030100', 'hf': '24', 'lon1': '127.7', 'lat1': '39.7', 'lon2': '133.6', 'lat2': '44.7', 'disp': 'A'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'lvl_lst'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'lon1'), ('named', 'lat1'), ('named', 'lon2'), ('named', 'lat2'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_grib_xz_txt1_2',
        title='2. 한국형수치예보모델(KIM) 자료 조회 / 2.2.2 특정 고도의 단면값',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_grib_xz_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'lvl_lst', 'tmfc', 'hf', 'map', 'lon1', 'lat1', 'lon2', 'lat2', 'disp'),
        sample_params={'group': 'KIML', 'nwp': 'l010', 'data': 'P', 'varn': '3005', 'lvl_lst': '1000,500', 'tmfc': '2026030100', 'hf': '24', 'map': 'F', 'lon1': '127.7', 'lat1': '39.7', 'lon2': '133.6', 'lat2': '44.7', 'disp': 'A'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'lvl_lst'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'map'), ('named', 'lon1'), ('named', 'lat1'), ('named', 'lon2'), ('named', 'lat2'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_grib_pt_txt1',
        title='2. 한국형수치예보모델(KIM) 자료 조회 / 2.3.1 임의 격자점',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_grib_pt_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'tmfc', 'hf', 'X', 'Y', 'disp', 'help'),
        sample_params={'group': 'KIMR', 'nwp': 'r030', 'data': 'P', 'varn': '0,3005', 'tmfc': '2026010100', 'hf': '24', 'X': '400', 'Y': '500', 'disp': 'A', 'help': '1'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'X'), ('named', 'Y'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_grib_pt_txt1_2',
        title='2. 한국형수치예보모델(KIM) 자료 조회 / 2.3.2 임의 고도, 임의 위경도',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_grib_pt_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'tmfc', 'hf', 'lon', 'lat', 'level', 'help'),
        sample_params={'group': 'KIML', 'nwp': 'l010', 'data': 'P', 'varn': '0', 'tmfc': '2026010100', 'hf': '0', 'lon': '125.5', 'lat': '37.5', 'level': '850', 'help': '0'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'lon'), ('named', 'lat'), ('named', 'level'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_grib_pt_tmfc',
        title='2. 한국형수치예보모델(KIM) 자료 조회 / 2.4 임의 격자점의 시계열자료(발표시간 기준)',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/url/kim_grib_pt_tmfc.php',
        parameters=('group', 'nwp', 'data', 'varn', 'tmfc', 'ef', 'X', 'Y', 'level', 'help'),
        sample_params={'group': 'KIMR', 'nwp': 'r030', 'data': 'P', 'varn': '0', 'tmfc': '2026030100', 'ef': '0,120,3', 'X': '300', 'Y': '200', 'level': '850', 'help': '1'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmfc'), ('named', 'ef'), ('named', 'X'), ('named', 'Y'), ('named', 'level'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_grib_pt_tmef',
        title='2. 한국형수치예보모델(KIM) 자료 조회 / 2.5 임의 격자점의 시계열자료(발효시간 기준)',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/url/kim_grib_pt_tmef.php',
        parameters=('group', 'nwp', 'data', 'varn', 'tmef', 'lon', 'lat', 'level', 'help'),
        sample_params={'group': 'KIML', 'nwp': 'l010', 'data': 'P', 'varn': '0', 'tmef': '2026030100', 'lon': '125.5', 'lat': '37.5', 'level': '850', 'help': '1'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmef'), ('named', 'lon'), ('named', 'lat'), ('named', 'level'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_model_info_service_get_kim_ldaps_unis_all',
        title='3. 한국형수치예보모델(KIM) 지역·국지예보모델(한반도·행정구역) 조회 / 3.1 국지예보모델단일면한반도조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ02/openApi/KIMModelInfoService/getKIMLdapsUnisAll',
        parameters=('baseTime', 'leadHour', 'dataTypeCd', 'dataType'),
        sample_params={'baseTime': '202603161500', 'leadHour': '0', 'dataTypeCd': 'temp', 'dataType': 'XML'},
        query_parts=(('named', 'baseTime'), ('named', 'leadHour'), ('named', 'dataTypeCd'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_model_info_service_get_kim_rdaps_unis_all',
        title='3. 한국형수치예보모델(KIM) 지역·국지예보모델(한반도·행정구역) 조회 / 3.2 지역예보모델단일면한반도조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ02/openApi/KIMModelInfoService/getKIMRdapsUnisAll',
        parameters=('baseTime', 'leadHour', 'dataTypeCd', 'dataType'),
        sample_params={'baseTime': '202603161500', 'leadHour': '0', 'dataTypeCd': 'temp', 'dataType': 'XML'},
        query_parts=(('named', 'baseTime'), ('named', 'leadHour'), ('named', 'dataTypeCd'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_model_info_service_get_kim_ldaps_unis_area',
        title='3. 한국형수치예보모델(KIM) 지역·국지예보모델(한반도·행정구역) 조회 / 3.3 국지예보모델단일면행정구역조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ02/openApi/KIMModelInfoService/getKIMLdapsUnisArea',
        parameters=('baseTime', 'dataTypeCd', 'dataType', 'dongCode'),
        sample_params={'baseTime': '202603161500', 'dataTypeCd': 'Humi', 'dataType': 'XML', 'dongCode': '1111051500'},
        query_parts=(('named', 'baseTime'), ('named', 'dataTypeCd'), ('named', 'dataType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_model_info_service_get_kim_rdaps_unis_area',
        title='3. 한국형수치예보모델(KIM) 지역·국지예보모델(한반도·행정구역) 조회 / 3.4 지역예보모델단일면행정구역조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ02/openApi/KIMModelInfoService/getKIMRdapsUnisArea',
        parameters=('baseTime', 'dataTypeCd', 'dataType', 'dongCode'),
        sample_params={'baseTime': '202603161500', 'dataTypeCd': 'Humi', 'dataType': 'XML', 'dongCode': '1111051500'},
        query_parts=(('named', 'baseTime'), ('named', 'dataTypeCd'), ('named', 'dataType'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_nc_xy_txt1',
        title='4. 한국형수치예보모델(KIM) 자료 조회 (12km, ~2025.11.25.) / 4.1.1 전체영역',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_nc_xy_txt1',
        parameters=('group', 'nwp', 'data', 'name', 'map', 'tmfc', 'hf', 'disp', 'help', 'level'),
        sample_params={'group': 'KIMG', 'nwp': 'NE36', 'data': 'U', 'name': 't2m', 'map': 'F', 'tmfc': '2024090100', 'hf': '0', 'disp': 'A', 'help': '1', 'level': '0'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'name'), ('named', 'map'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp'), ('named', 'help'), ('named', 'level')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_nc_xy_txt1_2',
        title='4. 한국형수치예보모델(KIM) 자료 조회 (12km, ~2025.11.25.) / 4.1.2 일부 격자영역',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_nc_xy_txt1',
        parameters=('group', 'nwp', 'data', 'name', 'map', 'sub', 'sm', 'tmfc', 'hf', 'disp', 'help', 'level'),
        sample_params={'group': 'KIMG', 'nwp': 'NE36', 'data': 'P', 'name': 'u', 'map': 'S', 'sub': '300,300,600,500', 'sm': '0', 'tmfc': '2024090100', 'hf': '0', 'disp': 'A', 'help': '1', 'level': '500'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'name'), ('named', 'map'), ('named', 'sub'), ('named', 'sm'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp'), ('named', 'help'), ('named', 'level')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_nc_pt_txt1',
        title='4. 한국형수치예보모델(KIM) 자료 조회 (12km, ~2025.11.25.) / 4.2.1 임의 격자점의 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_nc_pt_txt1',
        parameters=('group', 'nwp', 'data', 'name', 'tmfc', 'hf', 'disp', 'help', 'X', 'Y'),
        sample_params={'group': 'KIMG', 'nwp': 'NE36', 'data': 'P', 'name': 'T,q', 'tmfc': '2024090100', 'hf': '0', 'disp': 'A', 'help': '1', 'X': '50', 'Y': '100'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'name'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp'), ('named', 'help'), ('named', 'X'), ('named', 'Y')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_nc_pt_txt1_2',
        title='4. 한국형수치예보모델(KIM) 자료 조회 (12km, ~2025.11.25.) / 4.2.2 임의 위경도의 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-kim_nc_pt_txt1',
        parameters=('group', 'nwp', 'data', 'name', 'tmfc', 'hf', 'disp', 'help', 'lat', 'lon'),
        sample_params={'group': 'KIMG', 'nwp': 'NE36', 'data': 'P', 'name': 'u,w', 'tmfc': '2024090100', 'hf': '0', 'disp': 'A', 'help': '1', 'lat': '38', 'lon': '150'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'name'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp'), ('named', 'help'), ('named', 'lat'), ('named', 'lon'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_nc_xy_txt2',
        title='5. 한국형수치예보모델(KIM) 자료 조회 (8km, 2025.8.26.~) / 5.1.1 전체영역',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ01/cgi-bin/url/nph-kim_nc_xy_txt2',
        parameters=('group', 'nwp', 'data', 'name', 'map', 'tmfc', 'hf', 'disp', 'help', 'level'),
        sample_params={'group': 'KIMG', 'nwp': 'NE57', 'data': 'U', 'name': 't2m', 'map': 'F', 'tmfc': '2025090100', 'hf': '0', 'disp': 'A', 'help': '1', 'level': '0'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'name'), ('named', 'map'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp'), ('named', 'help'), ('named', 'level')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_nc_xy_txt2_2',
        title='5. 한국형수치예보모델(KIM) 자료 조회 (8km, 2025.8.26.~) / 5.1.2 일부 격자영역',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ01/cgi-bin/url/nph-kim_nc_xy_txt2',
        parameters=('group', 'nwp', 'data', 'name', 'map', 'sub', 'sm', 'tmfc', 'hf', 'disp', 'help', 'level'),
        sample_params={'group': 'KIMG', 'nwp': 'NE57', 'data': 'P', 'name': 'u', 'map': 'S', 'sub': '300,300,600,500', 'sm': '0', 'tmfc': '2025090100', 'hf': '0', 'disp': 'A', 'help': '1', 'level': '500'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'name'), ('named', 'map'), ('named', 'sub'), ('named', 'sm'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp'), ('named', 'help'), ('named', 'level')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_nc_pt_txt2',
        title='5. 한국형수치예보모델(KIM) 자료 조회 (8km, 2025.8.26.~) / 5.2.1 임의 격자점의 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ01/cgi-bin/url/nph-kim_nc_pt_txt2',
        parameters=('group', 'nwp', 'data', 'name', 'tmfc', 'hf', 'disp', 'help', 'X', 'Y'),
        sample_params={'group': 'KIMG', 'nwp': 'NE57', 'data': 'P', 'name': 'T,q', 'tmfc': '2025090100', 'hf': '0', 'disp': 'A', 'help': '1', 'X': '50', 'Y': '100'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'name'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp'), ('named', 'help'), ('named', 'X'), ('named', 'Y')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kim_nc_pt_txt2_2',
        title='5. 한국형수치예보모델(KIM) 자료 조회 (8km, 2025.8.26.~) / 5.2.2 임의 위경도의 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ01/cgi-bin/url/nph-kim_nc_pt_txt2',
        parameters=('group', 'nwp', 'data', 'name', 'tmfc', 'hf', 'disp', 'help', 'lat', 'lon'),
        sample_params={'group': 'KIMG', 'nwp': 'NE57', 'data': 'P', 'name': 'u,w', 'tmfc': '2025090100', 'hf': '0', 'disp': 'A', 'help': '1', 'lat': '38', 'lon': '150'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'name'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp'), ('named', 'help'), ('named', 'lat'), ('named', 'lon'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='marine_large_zone',
        title='6. 해구별 예측데이터 조회 / 6.1.1 대해구별 예측데이터 조회(단일 대해구)',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/url/marine_large_zone.php',
        parameters=('tma_fc', 'tma_ef', 'Lzone', 'help', 'disp'),
        sample_params={'tma_fc': '2025012500', 'tma_ef': '2025012500', 'Lzone': '1', 'help': '1', 'disp': '0'},
        query_parts=(('named', 'tma_fc'), ('named', 'tma_ef'), ('named', 'Lzone'), ('named', 'help'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='marine_small_zone',
        title='6. 해구별 예측데이터 조회 / 6.2.1 소해구별 예측데이터 조회서비스(단일 대해구, 단일 소해구)',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/url/marine_small_zone.php',
        parameters=('tma_fc', 'tma_ef', 'Lzone', 'Szone', 'disp', 'help'),
        sample_params={'tma_fc': '2025012500', 'tma_ef': '2025012609', 'Lzone': '1', 'Szone': '1', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tma_fc'), ('named', 'tma_ef'), ('named', 'Lzone'), ('named', 'Szone'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_latlon_api',
        title='7. 수치예보모델 격자데이터 위경도 조회 / 7.1 수치예보모델 격자데이터 위경도 조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ01/cgi-bin/url/nph-nwp_latlon_api',
        parameters=('nwp', 'latlon', 'disp'),
        sample_params={'nwp': 'k120', 'latlon': 'lon', 'disp': 'A'},
        query_parts=(('named', 'nwp'), ('named', 'latlon'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_latlon_file_down',
        title='7. 수치예보모델 격자데이터 위경도 조회 / 7.2 수치예보모델 격자데이터 위경도 파일(NetCDF) 다운로드',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ01/url/nwp_latlon_file_down.php',
        parameters=('nwp',),
        sample_params={'nwp': 'k128'},
        query_parts=(('named', 'nwp'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_header',
        title='8. 수치모델 GRIB파일 격자 및 변수 참고 정보 / 8.1 수치모델 GRIB파일 격자 및 변수 참고 정보 조회 서비스',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-nwp_header',
        parameters=('model', 'nwp', 'sub', 'tmfc', 'ef', 'help'),
        sample_params={'model': 'um', 'nwp': 'g128', 'sub': 'unis', 'tmfc': '202403010000', 'ef': '3', 'help': '1'},
        query_parts=(('named', 'model'), ('named', 'nwp'), ('named', 'sub'), ('named', 'tmfc'), ('named', 'ef'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_xy_txt1',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.1.1 해당 고도의 2차원 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-um_grib_xy_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'level', 'tmfc', 'hf', 'disp'),
        sample_params={'group': 'UMGL', 'nwp': 'N512', 'data': 'P', 'varn': '3005', 'level': '850', 'tmfc': '2016102800', 'hf': '24', 'disp': 'A'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'level'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_xy_txt1_2',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.1.2 일부 격자영역만',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-um_grib_xy_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'level', 'map', 'sub', 'sm', 'tmfc', 'hf', 'disp'),
        sample_params={'group': 'UMGL', 'nwp': 'N512', 'data': 'P', 'varn': '3005', 'level': '850', 'map': 'S', 'sub': '300,300,600,500', 'sm': '9', 'tmfc': '2016102800', 'hf': '24', 'disp': 'A'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'level'), ('named', 'map'), ('named', 'sub'), ('named', 'sm'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_xy_txt1_3',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.1.3 UMRG영역의 층후',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-um_grib_xy_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'level', 'map', 'sm', 'tmfc', 'hf', 'disp'),
        sample_params={'group': 'UMGL', 'nwp': 'N512', 'data': 'P', 'varn': '3012', 'level': '1000,700', 'map': 'R', 'sm': '9', 'tmfc': '2016102800', 'hf': '24', 'disp': 'A'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'level'), ('named', 'map'), ('named', 'sm'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_xz_txt1',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.2.1 단면도',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-um_grib_xz_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'lvl_lst', 'map', 'tmfc', 'hf', 'lon1', 'lat1', 'lon2', 'lat2', 'disp'),
        sample_params={'group': 'UMGL', 'nwp': 'N512', 'data': 'P', 'varn': '3005', 'lvl_lst': '', 'map': 'F', 'tmfc': '2016102800', 'hf': '24', 'lon1': '100.5', 'lat1': '10.6', 'lon2': '140.8', 'lat2': '60.3', 'disp': 'A'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'lvl_lst'), ('named', 'map'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'lon1'), ('named', 'lat1'), ('named', 'lon2'), ('named', 'lat2'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_pt_txt1',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.3.1 임의 격자점의 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-um_grib_pt_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'tmfc', 'hf', 'X', 'Y', 'disp', 'help'),
        sample_params={'group': 'UMGL', 'nwp': 'N128', 'data': 'P', 'varn': '0,3005', 'tmfc': '2021102800', 'hf': '24', 'X': '400', 'Y': '500', 'disp': 'A', 'help': '1'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'X'), ('named', 'Y'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_pt_txt1_2',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.3.2 임의 고도, 임의 격자점의 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-um_grib_pt_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'tmfc', 'hf', 'level', 'X', 'Y', 'disp', 'help'),
        sample_params={'group': 'UMGL', 'nwp': 'N768', 'data': 'P', 'varn': '3005', 'tmfc': '2016102800', 'hf': '24', 'level': '850,700', 'X': '400', 'Y': '500', 'disp': 'A', 'help': '1'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'level'), ('named', 'X'), ('named', 'Y'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_pt_txt1_3',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.3.3 임의 위경도의 자료',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/cgi-bin/url/nph-um_grib_pt_txt1',
        parameters=('group', 'nwp', 'data', 'varn', 'tmfc', 'hf', 'lon', 'lat', 'disp', 'help'),
        sample_params={'group': 'UMGL', 'nwp': 'N512', 'data': 'P', 'varn': '0,3005', 'tmfc': '2016102800', 'hf': '24', 'lon': '125.5', 'lat': '37.5', 'disp': 'A', 'help': '1'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmfc'), ('named', 'hf'), ('named', 'lon'), ('named', 'lat'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_pt_tmfc',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.4 임의 격자점의 시계열자료(발표시간 기준)',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/url/um_grib_pt_tmfc.php',
        parameters=('group', 'nwp', 'data', 'varn', 'tmfc', 'ef', 'X', 'Y', 'level', 'help'),
        sample_params={'group': 'UMGL', 'nwp': 'N512', 'data': 'P', 'varn': '0', 'tmfc': '2016102800', 'ef': '0,120,3', 'X': '300', 'Y': '200', 'level': '850', 'help': '1'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmfc'), ('named', 'ef'), ('named', 'X'), ('named', 'Y'), ('named', 'level'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='um_grib_pt_tmef',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.5 임의 격자점의 시계열자료(발효시간 기준)',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/url/um_grib_pt_tmef.php',
        parameters=('group', 'nwp', 'data', 'varn', 'tmef', 'lon', 'lat', 'level', 'help'),
        sample_params={'group': 'UMGL', 'nwp': 'N512', 'data': 'P', 'varn': '0', 'tmef': '2016102800', 'lon': '125.5', 'lat': '37.5', 'level': '850', 'help': '1'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'tmef'), ('named', 'lon'), ('named', 'lat'), ('named', 'level'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_grib_down',
        title='9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.6 해당 고도,변수의 GRIB파일 다운로드',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ06/url/nwp_grib_down.php',
        parameters=('group', 'nwp', 'data', 'varn', 'level', 'tmfc', 'hf'),
        sample_params={'group': 'UMGL', 'nwp': 'N512', 'data': 'P', 'varn': '3005', 'level': '850', 'tmfc': '2016102800', 'hf': '24'},
        query_parts=(('named', 'group'), ('named', 'nwp'), ('named', 'data'), ('named', 'varn'), ('named', 'level'), ('named', 'tmfc'), ('named', 'hf')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_model_info_service_get_ldaps_unis_all',
        title='10. 통합모델(UM) 지역·국지예보모델(한반도·행정구역) 조회 (~2026.3.31.) / 10.1 국지예보모델단일면한반도조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ02/openApi/NwpModelInfoService/getLdapsUnisAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'baseTime', 'leadHour', 'dataTypeCd'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'baseTime': '202001140300', 'leadHour': '1', 'dataTypeCd': 'Temp'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'baseTime'), ('named', 'leadHour'), ('named', 'dataTypeCd')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_model_info_service_get_ldaps_unis_area',
        title='10. 통합모델(UM) 지역·국지예보모델(한반도·행정구역) 조회 (~2026.3.31.) / 10.2 국지예보모델단일면행정구역조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ02/openApi/NwpModelInfoService/getLdapsUnisArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'baseTime', 'dongCode', 'dataTypeCd'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'baseTime': '201911120300', 'dongCode': '1100000000', 'dataTypeCd': 'Temp'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'baseTime'), ('named', 'dongCode'), ('named', 'dataTypeCd')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_model_info_service_get_rdaps_unis_all',
        title='10. 통합모델(UM) 지역·국지예보모델(한반도·행정구역) 조회 (~2026.3.31.) / 10.3 지역예보모델단일면한반도조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ02/openApi/NwpModelInfoService/getRdapsUnisAll',
        parameters=('pageNo', 'numOfRows', 'dataType', 'baseTime', 'leadHour', 'dataTypeCd', 'dongCode'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'baseTime': '201911120300', 'leadHour': '0', 'dataTypeCd': 'rain', 'dongCode': '1100000000'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'baseTime'), ('named', 'leadHour'), ('named', 'dataTypeCd'), ('named', 'dongCode')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='nwp_model_info_service_get_rdaps_unis_area',
        title='10. 통합모델(UM) 지역·국지예보모델(한반도·행정구역) 조회 (~2026.3.31.) / 10.4 지역예보모델단일면행정구역조회',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        path='/api/typ02/openApi/NwpModelInfoService/getRdapsUnisArea',
        parameters=('pageNo', 'numOfRows', 'dataType', 'baseTime', 'dongCode', 'dataTypeCd'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'baseTime': '201911120300', 'dongCode': '1100000000', 'dataTypeCd': 'Temp'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'baseTime'), ('named', 'dongCode'), ('named', 'dataTypeCd')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_nph_qpf_ana_img',
        title='1. (그래픽) 초단기강수예측 조회',
        category_id=9,
        category_name='수치모델',
        service_id=282,
        service_name='초단기예측',
        path='/api/typ03/cgi/dfs/nph-qpf_ana_img',
        parameters=('eva', 'tm', 'qpf', 'ef', 'map', 'grid', 'legend', 'size', 'zoom_level', 'zoom_x', 'zoom_y', 'stn', 'x1', 'y1'),
        sample_params={'eva': '1', 'tm': '202212221350', 'qpf': 'B', 'ef': '360', 'map': 'HR', 'grid': '2', 'legend': '1', 'size': '600', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'stn': '108', 'x1': '470', 'y1': '575'},
        query_parts=(('named', 'eva'), ('named', 'tm'), ('named', 'qpf'), ('named', 'ef'), ('named', 'map'), ('named', 'grid'), ('named', 'legend'), ('named', 'size'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'stn'), ('named', 'x1'), ('named', 'y1')),
        response_kind='image',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_recreate_img_url',
        title='1. (그래픽) 분석일기도 조회 / 1.1 분석일기도',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retRecreateImgUrl.kfrm',
        parameters=('analTime', 'isTyp', 'imageType', 'groupName', 'meta'),
        sample_params={'analTime': '202305050000', 'isTyp': 'false', 'imageType': 'png', 'groupName': '925_default', 'meta': '0'},
        query_parts=(('named', 'analTime'), ('named', 'isTyp'), ('named', 'imageType'), ('named', 'groupName'), ('named', 'meta')),
        response_kind='image',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_composite2_img_url',
        title='2. (그래픽) 지상 해면기압, 누적강수량 예상일기도 조회(UM) / 2.1 지상 해면기압, 누적강수량 예상일기도',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retComposite2ImgUrl.kfrm',
        parameters=('analTime', 'foreTime'),
        sample_params={'analTime': '202305150000', 'foreTime': '202305150000'},
        query_parts=(('named', 'analTime'), ('named', 'foreTime')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_composite1_img_url',
        title='3. (그래픽) 500hPa 고도, 기온, 상대와도 예상일기도 조회(UM) / 3.1 500hPa 고도, 기온, 상대와도 예상일기도',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retComposite1ImgUrl.kfrm',
        parameters=('analTime', 'foreTime'),
        sample_params={'analTime': '202305150000', 'foreTime': '202305150000'},
        query_parts=(('named', 'analTime'), ('named', 'foreTime')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_model_img_url',
        title='4. (그래픽) 수치예보모델일기도 조회 / 4.1 수치모델일기도',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retModelImgUrl.kfrm',
        parameters=('modl', 'varGrp', 'var', 'lev', 'analTime', 'foreTime', 'PROJ', 'mapRange', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'basicSmtLvl', 'basicTotSmtLvl', 'repDispCd', 'symblDispType', 'isRasterFillCheck', 'meta', 'symbl'),
        sample_params={'modl': 'GDAPS_KIM', 'varGrp': 'PRSS_HGT', 'var': 'HGT', 'lev': '1000', 'analTime': '202305150000', 'foreTime': '202305150000', 'PROJ': 'LCC', 'mapRange': 'EASIA', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'basicSmtLvl': '3', 'basicTotSmtLvl': '5', 'repDispCd': 'L', 'symblDispType': '', 'isRasterFillCheck': 'N', 'meta': '0', 'symbl': '1'},
        query_parts=(('named', 'modl'), ('named', 'varGrp'), ('named', 'var'), ('named', 'lev'), ('named', 'analTime'), ('named', 'foreTime'), ('named', 'PROJ'), ('named', 'mapRange'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'basicSmtLvl'), ('named', 'basicTotSmtLvl'), ('named', 'repDispCd'), ('named', 'symblDispType'), ('named', 'isRasterFillCheck'), ('named', 'meta'), ('named', 'symbl')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_fore_img_url',
        title='4. (그래픽) 수치예보모델일기도 조회 / 4.2 불안정도, 전선 등 조회',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retForeImgUrl.kfrm',
        parameters=('varGrp', 'var', 'modl', 'lev', 'analTime', 'foreTime', 'PROJ', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'basicSmtLvl', 'basicTotSmtLvl', 'repDispCd', 'symblDispType', 'isRasterFillCheck'),
        sample_params={'varGrp': 'INSTB_IDX', 'var': 'KI', 'modl': 'GDAPS', 'lev': '850', 'analTime': '202305180000', 'foreTime': '202305180000', 'PROJ': 'LCC', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'basicSmtLvl': '1', 'basicTotSmtLvl': '5', 'repDispCd': 'F', 'symblDispType': '', 'isRasterFillCheck': 'N'},
        query_parts=(('named', 'varGrp'), ('named', 'var'), ('named', 'modl'), ('named', 'lev'), ('named', 'analTime'), ('named', 'foreTime'), ('named', 'PROJ'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'basicSmtLvl'), ('named', 'basicTotSmtLvl'), ('named', 'repDispCd'), ('named', 'symblDispType'), ('named', 'isRasterFillCheck')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_ens_img_url',
        title='5. (그래픽) 수치예보모델 앙상블일기도 조회 / 5.1 수치모델 앙상블일기도',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retEnsImgUrl.kfrm',
        parameters=('modl', 'ensType', 'varGrp', 'var', 'mem', 'lev', 'analTime', 'foreTime', 'PROJ', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'basicTotSmtLvl', 'repDispCd', 'symblDispType', 'isRasterFillCheck', 'meta', 'symbl'),
        sample_params={'modl': 'UMGE', 'ensType': 'MEMBS', 'varGrp': 'PRSS_HGT', 'var': '24HHC', 'mem': 'm00', 'lev': '500', 'analTime': '202305150000', 'foreTime': '202305150000', 'PROJ': 'LCC', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'basicTotSmtLvl': '5', 'repDispCd': 'F', 'symblDispType': '', 'isRasterFillCheck': 'N', 'meta': '0', 'symbl': '1'},
        query_parts=(('named', 'modl'), ('named', 'ensType'), ('named', 'varGrp'), ('named', 'var'), ('named', 'mem'), ('named', 'lev'), ('named', 'analTime'), ('named', 'foreTime'), ('named', 'PROJ'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'basicTotSmtLvl'), ('named', 'repDispCd'), ('named', 'symblDispType'), ('named', 'isRasterFillCheck'), ('named', 'meta'), ('named', 'symbl')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_ocean_img_url',
        title='6. (그래픽) 파랑·폭풍해일모델일기도 조회 / 6.1 파랑·폭풍해일모델일기도',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retOceanImgUrl.kfrm',
        parameters=('modlGrp', 'modl', 'var', 'mem', 'lev', 'analTime', 'foreTime', 'PROJ', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'basicTotSmtLvl', 'repDispCd', 'symblDispType', 'isRasterFillCheck', 'meta', 'symbl'),
        sample_params={'modlGrp': 'GWW', 'modl': 'GWW3', 'var': 'WSPD_SNW', 'mem': '0000', 'lev': '-999999', 'analTime': '201705110000', 'foreTime': '201705110000', 'PROJ': 'LCC', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'basicTotSmtLvl': '5', 'repDispCd': 'S', 'symblDispType': 'W', 'isRasterFillCheck': 'N', 'meta': '0', 'symbl': '1'},
        query_parts=(('named', 'modlGrp'), ('named', 'modl'), ('named', 'var'), ('named', 'mem'), ('named', 'lev'), ('named', 'analTime'), ('named', 'foreTime'), ('named', 'PROJ'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'basicTotSmtLvl'), ('named', 'repDispCd'), ('named', 'symblDispType'), ('named', 'isRasterFillCheck'), ('named', 'meta'), ('named', 'symbl')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_crss_sctn_img_url',
        title='7. (그래픽) 연직단면도 조회 / 7.1 연직단면도',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retCrssSctnImgUrl.kfrm',
        parameters=('modelCd', 'variable', 'isFill3', 'analTime', 'foreTime', 'locationLon01', 'locationLat01', 'locationLon02', 'locationLat02', 'minPresAlt', 'maxPresAlt', 'log', 'width', 'height', 'layerInfo'),
        sample_params={'modelCd': 'GDAPS', 'variable': 'HGT', 'isFill3': 'on', 'analTime': '202307090000', 'foreTime': '202307090000', 'locationLon01': '120.66129962381797', 'locationLat01': '36.91146898896052', 'locationLon02': '133.3912129370549', 'locationLat02': '37.51263883713012', 'minPresAlt': '50', 'maxPresAlt': '1000', 'log': 'Y', 'width': '1108', 'height': '625', 'layerInfo': 'Y'},
        query_parts=(('named', 'modelCd'), ('named', 'variable'), ('named', 'variable'), ('named', 'variable'), ('named', 'isFill3'), ('named', 'analTime'), ('named', 'foreTime'), ('named', 'locationLon01'), ('named', 'locationLat01'), ('named', 'locationLon02'), ('named', 'locationLat02'), ('named', 'minPresAlt'), ('named', 'maxPresAlt'), ('named', 'log'), ('named', 'width'), ('named', 'height'), ('named', 'layerInfo')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_back_map_url',
        title='8. (그래픽) 지도, 경위도선, 관측자료 조회 / 8.1 지도',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retBackMapUrl.kfrm',
        parameters=('type', 'projection', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'meta'),
        sample_params={'type': 'SL', 'projection': 'LCC', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'meta': '0'},
        query_parts=(('named', 'type'), ('named', 'projection'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'meta')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_obs_img_url',
        title='8. (그래픽) 지도, 경위도선, 관측자료 조회 / 8.3.1 레이더 합성영상',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retObsImgUrl.kfrm',
        parameters=('obs', 'varGrp', 'var', 'lev', 'analTime', 'PROJ', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'basicSmtLvl', 'basicTotSmtLvl', 'repDispCd', 'symblDispType', 'meta'),
        sample_params={'obs': 'CPSTRDR', 'varGrp': 'RDR_QCD', 'var': 'HSR', 'lev': '-999999', 'analTime': '202307071500', 'PROJ': 'LCC', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'basicSmtLvl': '3', 'basicTotSmtLvl': '5', 'repDispCd': '', 'symblDispType': '', 'meta': '0'},
        query_parts=(('named', 'obs'), ('named', 'varGrp'), ('named', 'var'), ('named', 'lev'), ('named', 'analTime'), ('named', 'PROJ'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'basicSmtLvl'), ('named', 'basicTotSmtLvl'), ('named', 'repDispCd'), ('named', 'symblDispType'), ('named', 'meta')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_mdl_sample_data_url',
        title='8. (그래픽) 지도, 경위도선, 관측자료 조회 / 8.4 지점 추출',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retMdlSampleDataUrl.kfrm',
        parameters=('menuGrpCd', 'menu01', 'menu02', 'menu03', 'varListCd', 'vrtcLayrCd', 'analTime', 'foreTime', 'basicSmtLvl', 'location', 'project', 'meta'),
        sample_params={'menuGrpCd': 'VAR', 'menu01': 'PRSS_TMP', 'menu02': 'TMP', 'menu03': 'GDAPS', 'varListCd': 'TMP', 'vrtcLayrCd': '925', 'analTime': '201705050000', 'foreTime': '201705050000', 'basicSmtLvl': '3', 'location': '126.966,37.571', 'project': 'LCC', 'meta': '1'},
        query_parts=(('named', 'menuGrpCd'), ('named', 'menu01'), ('named', 'menu02'), ('named', 'menu03'), ('named', 'varListCd'), ('named', 'vrtcLayrCd'), ('named', 'analTime'), ('named', 'foreTime'), ('named', 'basicSmtLvl'), ('named', 'location'), ('named', 'project'), ('named', 'meta')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_model_img_url_2',
        title='그래픽 API 활용 예제 예제',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retModelImgUrl.kfrm',
        parameters=('modl', 'varGrp', 'var', 'lev', 'analTime', 'foreTime', 'PROJ', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'basicSmtLvl', 'basicTotSmtLvl', 'repDispCd', 'symblDispType', 'isRasterFillCheck', 'meta', 'symbl'),
        sample_params={'modl': 'GDAPS_KIM', 'varGrp': 'UNIS_SFC', 'var': 'TPW', 'lev': '1000', 'analTime': '202306280000', 'foreTime': '202306280000', 'PROJ': 'LCC', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'basicSmtLvl': '3', 'basicTotSmtLvl': '1', 'repDispCd': 'F', 'symblDispType': '', 'isRasterFillCheck': 'N', 'meta': '0', 'symbl': '1'},
        query_parts=(('named', 'modl'), ('named', 'varGrp'), ('named', 'var'), ('named', 'lev'), ('named', 'analTime'), ('named', 'foreTime'), ('named', 'PROJ'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'basicSmtLvl'), ('named', 'basicTotSmtLvl'), ('named', 'repDispCd'), ('named', 'symblDispType'), ('named', 'isRasterFillCheck'), ('named', 'meta'), ('named', 'symbl')),
        response_kind='image',
        source='attachment:main.txt',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_back_map_url_2',
        title='그래픽 API 활용 예제 예제',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retBackMapUrl.kfrm',
        parameters=('type', 'projection', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'meta', 'mdl', 'basicSmtLvl'),
        sample_params={'type': 'WC', 'projection': 'LCC', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'meta': '0', 'mdl': 'GDAPS_KIM', 'basicSmtLvl': '3'},
        query_parts=(('named', 'type'), ('named', 'projection'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'meta'), ('named', 'mdl'), ('named', 'basicSmtLvl')),
        response_kind='image',
        source='attachment:main.txt',
    ),
    ApiHubEndpointSpec(
        name='api_iwa_img_url_api_ret_grid_img',
        title='그래픽 API 활용 예제 예제',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        path='/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retGridImg.kfrm',
        parameters=('PROJ', 'ZOOMLVL', 'stLon', 'stLat', 'edLon', 'edLat', 'contourLineColor', 'contourLineDiv', 'contourLineThck', 'meta', 'mdl', 'basicSmtLvl'),
        sample_params={'PROJ': 'LCC', 'ZOOMLVL': '7', 'stLon': '48.19729473179383', 'stLat': '36.05394599513232', 'edLon': '162.3512886531648', 'edLat': '3.3720585707135684', 'contourLineColor': '0x000000', 'contourLineDiv': 'D', 'contourLineThck': '1', 'meta': '0', 'mdl': 'GDAPS_KIM', 'basicSmtLvl': '3'},
        query_parts=(('named', 'PROJ'), ('named', 'ZOOMLVL'), ('named', 'stLon'), ('named', 'stLat'), ('named', 'edLon'), ('named', 'edLat'), ('named', 'contourLineColor'), ('named', 'contourLineDiv'), ('named', 'contourLineThck'), ('named', 'meta'), ('named', 'mdl'), ('named', 'basicSmtLvl')),
        response_kind='image',
        source='attachment:main.txt',
    ),
    ApiHubEndpointSpec(
        name='wthr_chart_info_service_get_auxillary_chart',
        title='1. 보조일기도 조회 / 1.1 보조일기도',
        category_id=9,
        category_name='수치모델',
        service_id=989,
        service_name='분석일기도',
        path='/api/typ02/openApi/WthrChartInfoService/getAuxillaryChart',
        parameters=('pageNo', 'numOfRows', 'dataType', 'code1', 'code2', 'time'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'code1': 'N500', 'code2': 'ANL', 'time': '20151013'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'code1'), ('named', 'code2'), ('named', 'time')),
        response_kind='structured',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_chart_info_service_get_surface_chart',
        title='2. 지상일기도 조회 / 2.1 지상일기도',
        category_id=9,
        category_name='수치모델',
        service_id=989,
        service_name='분석일기도',
        path='/api/typ02/openApi/WthrChartInfoService/getSurfaceChart',
        parameters=('pageNo', 'numOfRows', 'dataType', 'code', 'time'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'code': '24', 'time': '20151013'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'code'), ('named', 'time')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='fct_shrt_reg',
        title='1. 단기예보자료(2001년 2월 이후) 조회 / 1.1 단기 예보구역',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/url/fct_shrt_reg.php',
        parameters=('tmfc',),
        sample_params={'tmfc': '0'},
        query_parts=(('named', 'tmfc'),),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='fct_afs_ds',
        title='1. 단기예보자료(2001년 2월 이후) 조회 / 1.2 단기 개황, disp=1(JSON)',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/url/fct_afs_ds.php',
        parameters=('stn', 'tmfc1', 'tmfc2', 'disp', 'help'),
        sample_params={'stn': '', 'tmfc1': '2013121106', 'tmfc2': '2013121118', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'stn'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='fct_afs_dl',
        title='1. 단기예보자료(2001년 2월 이후) 조회 / 1.3 단기 육상예보',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/url/fct_afs_dl.php',
        parameters=('reg', 'tmfc1', 'tmfc2', 'disp', 'help'),
        sample_params={'reg': '', 'tmfc1': '2013121106', 'tmfc2': '2013121118', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'reg'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='fct_afs_dl2',
        title='1. 단기예보자료(2001년 2월 이후) 조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/url/fct_afs_dl2.php',
        parameters=('reg', 'tmfc1', 'tmfc2', 'disp', 'help'),
        sample_params={'reg': '', 'tmfc1': '2020052505', 'tmfc2': '2020052517', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'reg'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='fct_afs_do',
        title='1. 단기예보자료(2001년 2월 이후) 조회 / 1.5 단기 해상예보',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/url/fct_afs_do.php',
        parameters=('reg', 'tmfc1', 'tmfc2', 'disp', 'help'),
        sample_params={'reg': '', 'tmfc1': '2013121106', 'tmfc2': '2013121118', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'reg'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_shrt_grd',
        title='2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.1 단기예보',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/cgi-bin/url/nph-dfs_shrt_grd',
        parameters=('tmfc', 'tmef', 'vars'),
        sample_params={'tmfc': '2024022505', 'tmef': '2024022506', 'vars': 'TMP'},
        query_parts=(('named', 'tmfc'), ('named', 'tmef'), ('named', 'vars')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_vsrt_grd',
        title='2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.2 초단기예보',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/cgi-bin/url/nph-dfs_vsrt_grd',
        parameters=('tmfc', 'tmef', 'vars'),
        sample_params={'tmfc': '202403011010', 'tmef': '2024030111', 'vars': 'T1H'},
        query_parts=(('named', 'tmfc'), ('named', 'tmef'), ('named', 'vars')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_odam_grd',
        title='2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.3 실황',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/cgi-bin/url/nph-dfs_odam_grd',
        parameters=('tmfc', 'vars'),
        sample_params={'tmfc': '202403051010', 'vars': 'T1H'},
        query_parts=(('named', 'tmfc'), ('named', 'vars')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_xy_lonlat',
        title='2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.4.1 동네예보 격자 번호 → 위·경도 변환',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/cgi-bin/url/nph-dfs_xy_lonlat',
        parameters=('x', 'y', 'help'),
        sample_params={'x': '60', 'y': '127', 'help': '1'},
        query_parts=(('named', 'x'), ('named', 'y'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_xy_lonlat_2',
        title='2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.4.2 임의 위·경도 → 인근 동네예보 격자 번호 변환',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/cgi-bin/url/nph-dfs_xy_lonlat',
        parameters=('lon', 'lat', 'help'),
        sample_params={'lon': '127.5', 'lat': '36.5', 'help': '0'},
        query_parts=(('named', 'lon'), ('named', 'lat'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_msg_service_get_wthr_situation',
        title='3. 동네예보 통보문 조회 / 3.1 기상개황조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstMsgService/getWthrSituation',
        parameters=('pageNo', 'numOfRows', 'dataType', 'stnId'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'stnId': '108'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'stnId')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_msg_service_get_land_fcst',
        title='3. 동네예보 통보문 조회 / 3.2 육상예보조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstMsgService/getLandFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'regId'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'regId': '11A00101'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'regId')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_msg_service_get_land_fcst_2',
        title='3. 동네예보 통보문 조회 / 3.2 육상예보조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstMsgService/getLandFcst',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML®Id=11A00101'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_msg_service_get_sea_fcst',
        title='3. 동네예보 통보문 조회 / 3.3 해상예보조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstMsgService/getSeaFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'regId'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'regId': '12A20100'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'regId')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_msg_service_get_sea_fcst_2',
        title='3. 동네예보 통보문 조회 / 3.3 해상예보조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstMsgService/getSeaFcst',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML®Id=12A20100'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_info_service_2_0_get_ultra_srt_ncst',
        title='4. 동네예보(초단기실황·초단기예보·단기예보) 조회 / 4.1 초단기실황조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstInfoService_2.0/getUltraSrtNcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'base_date', 'base_time', 'nx', 'ny'),
        sample_params={'pageNo': '1', 'numOfRows': '1000', 'dataType': 'XML', 'base_date': '20210628', 'base_time': '0600', 'nx': '55', 'ny': '127'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'base_date'), ('named', 'base_time'), ('named', 'nx'), ('named', 'ny')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_info_service_2_0_get_ultra_srt_fcst',
        title='4. 동네예보(초단기실황·초단기예보·단기예보) 조회 / 4.2 초단기예보조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstInfoService_2.0/getUltraSrtFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'base_date', 'base_time', 'nx', 'ny'),
        sample_params={'pageNo': '1', 'numOfRows': '1000', 'dataType': 'XML', 'base_date': '20210628', 'base_time': '0630', 'nx': '55', 'ny': '127'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'base_date'), ('named', 'base_time'), ('named', 'nx'), ('named', 'ny')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_info_service_2_0_get_vilage_fcst',
        title='4. 동네예보(초단기실황·초단기예보·단기예보) 조회 / 4.3 단기예보조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstInfoService_2.0/getVilageFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'base_date', 'base_time', 'nx', 'ny'),
        sample_params={'pageNo': '1', 'numOfRows': '1000', 'dataType': 'XML', 'base_date': '20210628', 'base_time': '0500', 'nx': '55', 'ny': '127'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'base_date'), ('named', 'base_time'), ('named', 'nx'), ('named', 'ny')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='vilage_fcst_info_service_2_0_get_fcst_version',
        title='4. 동네예보(초단기실황·초단기예보·단기예보) 조회 / 4.4 예보버전조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ02/openApi/VilageFcstInfoService_2.0/getFcstVersion',
        parameters=('pageNo', 'numOfRows', 'dataType', 'ftype', 'basedatetime'),
        sample_params={'pageNo': '1', 'numOfRows': '1000', 'dataType': 'XML', 'ftype': 'ODAM', 'basedatetime': '202106280800'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'ftype'), ('named', 'basedatetime')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_nph_dfs_shrt_ana_5d_test',
        title='5. (그래픽) 동네예보 분포도',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ03/cgi/dfs/nph-dfs_shrt_ana_5d_test',
        parameters=('data0', 'data1', 'tm_ef', 'tm_fc', 'dtm', 'map', 'mask', 'color', 'size', 'effect', 'overlay', 'zoom_rate', 'zoom_level', 'zoom_x', 'zoom_y', 'auto_man', 'mode', 'interval', 'rand'),
        sample_params={'data0': 'GEMD', 'data1': 'PTY', 'tm_ef': '202212260000', 'tm_fc': '202212221400', 'dtm': 'H0', 'map': 'G1', 'mask': 'M', 'color': 'E', 'size': '600', 'effect': 'NTL', 'overlay': 'S', 'zoom_rate': '2', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'auto_man': 'm', 'mode': 'I', 'interval': '1', 'rand': '1412'},
        query_parts=(('named', 'data0'), ('named', 'data1'), ('named', 'tm_ef'), ('named', 'tm_fc'), ('named', 'dtm'), ('named', 'map'), ('named', 'mask'), ('named', 'color'), ('named', 'size'), ('named', 'effect'), ('named', 'overlay'), ('named', 'zoom_rate'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'auto_man'), ('named', 'mode'), ('named', 'interval'), ('named', 'rand')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_nph_dfs_vsrt_ana2',
        title='6. (그래픽) 초단기예보 분포도',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ03/cgi/dfs/nph-dfs_vsrt_ana2',
        parameters=('data0', 'tm_fc', 'data1', 'tm_ef', 'dtm', 'map', 'mask', 'color', 'size', 'effect', 'overlay', 'zoom_rate', 'zoom_level', 'zoom_x', 'zoom_y', 'auto_man', 'mode', 'rand'),
        sample_params={'data0': 'GEMD', 'tm_fc': '202212221420', 'data1': 'SKY', 'tm_ef': '202212221500', 'dtm': 'H0', 'map': 'G1', 'mask': 'M', 'color': 'E', 'size': '600', 'effect': 'GTL', 'overlay': 'S', 'zoom_rate': '2', 'zoom_level': '0', 'zoom_x': '0000000', 'zoom_y': '0000000', 'auto_man': 'm', 'mode': 'I', 'rand': '2937'},
        query_parts=(('named', 'data0'), ('named', 'tm_fc'), ('named', 'data1'), ('named', 'tm_ef'), ('named', 'dtm'), ('named', 'map'), ('named', 'mask'), ('named', 'color'), ('named', 'size'), ('named', 'effect'), ('named', 'overlay'), ('named', 'zoom_rate'), ('named', 'zoom_level'), ('named', 'zoom_x'), ('named', 'zoom_y'), ('named', 'auto_man'), ('named', 'mode'), ('named', 'rand')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_latlon_api',
        title='7. 동네예보 격자데이터 위경도 조회 / 7.1 동네예보 격자데이터 위경도 조회',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/cgi-bin/url/nph-dfs_latlon_api',
        parameters=('fct', 'latlon', 'disp'),
        sample_params={'fct': 'SHRT', 'latlon': 'lon', 'disp': 'A'},
        query_parts=(('named', 'fct'), ('named', 'latlon'), ('named', 'disp')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='dfs_latlon_file_down',
        title='7. 동네예보 격자데이터 위경도 조회 / 7.2 동네예보 격자데이터 위경도 파일(NetCDF) 다운로드',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        path='/api/typ01/url/dfs_latlon_file_down.php',
        parameters=('fct',),
        sample_params={'fct': 'SHRT'},
        query_parts=(('named', 'fct'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='fct_medm_reg',
        title='1. 중기예보자료(2001년 2월 이후) 조회 / 1.1 중기 예보구역',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ01/url/fct_medm_reg.php',
        parameters=('tmfc',),
        sample_params={'tmfc': '0'},
        query_parts=(('named', 'tmfc'),),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='fct_afs_ws',
        title='1. 중기예보자료(2001년 2월 이후) 조회 / 1.2 중기 개황, disp=1(JSON)',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ01/url/fct_afs_ws.php',
        parameters=('stn', 'tmfc1', 'tmfc2', 'disp', 'help'),
        sample_params={'stn': '', 'tmfc1': '2013121106', 'tmfc2': '2013121118', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'stn'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='fct_afs_wl',
        title='1. 중기예보자료(2001년 2월 이후) 조회 / 1.3 중기 육상예보',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ01/url/fct_afs_wl.php',
        parameters=('reg', 'tmfc1', 'tmfc2', 'tmef1', 'tmef2', 'disp', 'help'),
        sample_params={'reg': '', 'tmfc1': '2013121106', 'tmfc2': '2013121118', 'tmef1': '20131214', 'tmef2': '20131219', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'reg'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'tmef1'), ('named', 'tmef2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='fct_afs_wc',
        title='1. 중기예보자료(2001년 2월 이후) 조회 / 1.4 중기 기온예보',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ01/url/fct_afs_wc.php',
        parameters=('reg', 'tmfc1', 'tmfc2', 'tmef1', 'tmef2', 'disp', 'help'),
        sample_params={'reg': '', 'tmfc1': '2013121106', 'tmfc2': '2013121118', 'tmef1': '20131214', 'tmef2': '20131219', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'reg'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'tmef1'), ('named', 'tmef2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='fct_afs_wo',
        title='1. 중기예보자료(2001년 2월 이후) 조회 / 1.5 중기 해상예보',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ01/url/fct_afs_wo.php',
        parameters=('reg', 'tmfc1', 'tmfc2', 'tmef1', 'tmef2', 'disp', 'help'),
        sample_params={'reg': '', 'tmfc1': '2013121106', 'tmfc2': '2013121118', 'tmef1': '20131214', 'tmef2': '20131219', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'reg'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'tmef1'), ('named', 'tmef2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='mid_fcst_info_service_get_mid_sea_fcst',
        title='2. 중기예보 조회 / 2.1 중기해상예보조회',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ02/openApi/MidFcstInfoService/getMidSeaFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'regId', 'tmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'regId': '12A20000', 'tmFc': '201404080600'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'regId'), ('named', 'tmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='mid_fcst_info_service_get_mid_sea_fcst_2',
        title='2. 중기예보 조회 / 2.1 중기해상예보조회',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ02/openApi/MidFcstInfoService/getMidSeaFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'tmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML®Id=12A20000', 'tmFc': '201404080600'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'tmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='mid_fcst_info_service_get_mid_ta',
        title='2. 중기예보 조회 / 2.2 중기기온조회',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ02/openApi/MidFcstInfoService/getMidTa',
        parameters=('pageNo', 'numOfRows', 'dataType', 'regId', 'tmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'regId': '11B10101', 'tmFc': '201309030600'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'regId'), ('named', 'tmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='mid_fcst_info_service_get_mid_ta_2',
        title='2. 중기예보 조회 / 2.2 중기기온조회',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ02/openApi/MidFcstInfoService/getMidTa',
        parameters=('pageNo', 'numOfRows', 'dataType', 'tmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML®Id=11B10101', 'tmFc': '201309030600'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'tmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='mid_fcst_info_service_get_mid_land_fcst',
        title='2. 중기예보 조회 / 2.3 중기육상예보조회',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ02/openApi/MidFcstInfoService/getMidLandFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'regId', 'tmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'regId': '11B00000', 'tmFc': '202107300600'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'regId'), ('named', 'tmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='mid_fcst_info_service_get_mid_land_fcst_2',
        title='2. 중기예보 조회 / 2.3 중기육상예보조회',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ02/openApi/MidFcstInfoService/getMidLandFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'tmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML®Id=11B00000', 'tmFc': '202107300600'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'tmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='mid_fcst_info_service_get_mid_fcst',
        title='2. 중기예보 조회 / 2.4 중기전망조회',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        path='/api/typ02/openApi/MidFcstInfoService/getMidFcst',
        parameters=('pageNo', 'numOfRows', 'dataType', 'stnId', 'tmFc'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'stnId': '108', 'tmFc': '201310170600'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'stnId'), ('named', 'tmFc')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wrn_reg',
        title='1. 특.정보 자료 조회 / 1.1 특보구역',
        category_id=10,
        category_name='예특보',
        service_id=288,
        service_name='기상특보',
        path='/api/typ01/url/wrn_reg.php',
        parameters=('tmfc',),
        sample_params={'tmfc': '0'},
        query_parts=(('named', 'tmfc'),),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='wrn_met_data',
        title='1. 특.정보 자료 조회 / 1.2 특보자료',
        category_id=10,
        category_name='예특보',
        service_id=288,
        service_name='기상특보',
        path='/api/typ01/url/wrn_met_data.php',
        parameters=('reg', 'wrn', 'tmfc1', 'tmfc2', 'disp', 'help'),
        sample_params={'reg': '0', 'wrn': 'A', 'tmfc1': '201501010000', 'tmfc2': '201502010000', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'reg'), ('named', 'wrn'), ('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='wrn_inf_rpt',
        title='1. 특.정보 자료 조회 / 1.3 기상정보',
        category_id=10,
        category_name='예특보',
        service_id=288,
        service_name='기상특보',
        path='/api/typ01/url/wrn_inf_rpt.php',
        parameters=('tmfc1', 'tmfc2', 'stn', 'disp', 'help'),
        sample_params={'tmfc1': '201505010000', 'tmfc2': '201506010000', 'stn': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'stn'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='wthr_cmt_rpt',
        title='1. 특.정보 자료 조회 / 1.4 날씨해설',
        category_id=10,
        category_name='예특보',
        service_id=288,
        service_name='기상특보',
        path='/api/typ01/url/wthr_cmt_rpt.php',
        parameters=('tmfc1', 'tmfc2', 'stn', 'subcd', 'disp', 'help'),
        sample_params={'tmfc1': '202004130000', 'tmfc2': '202004140000', 'stn': '0', 'subcd': '0', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'stn'), ('named', 'subcd'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='wrn_now_data',
        title='2. 특보현황 조회',
        category_id=10,
        category_name='예특보',
        service_id=288,
        service_name='기상특보',
        path='/api/typ01/url/wrn_now_data.php',
        parameters=('fe', 'tm', 'disp', 'help'),
        sample_params={'fe': 'f', 'tm': '', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'fe'), ('named', 'tm'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wrn_now_data_new',
        title='2. 특보현황 조회',
        category_id=10,
        category_name='예특보',
        service_id=288,
        service_name='기상특보',
        path='/api/typ01/url/wrn_now_data_new.php',
        parameters=('fe', 'tm', 'disp', 'help'),
        sample_params={'fe': 'f', 'tm': '', 'disp': '0', 'help': '1'},
        query_parts=(('named', 'fe'), ('named', 'tm'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wrn_nph_wrn7',
        title='3. 특보 발표/발효 현황 이미지 조회 / 3.1 임의지역 특보이미지',
        category_id=10,
        category_name='예특보',
        service_id=288,
        service_name='기상특보',
        path='/api/typ03/cgi/wrn/nph-wrn7',
        parameters=('out', 'tmef', 'city', 'name', 'tm', 'lon', 'lat', 'range', 'size', 'wrn'),
        sample_params={'out': '0', 'tmef': '1', 'city': '1', 'name': '0', 'tm': '201611082300', 'lon': '127.7', 'lat': '36.1', 'range': '300', 'size': '685', 'wrn': 'W,R,C,D,O,V,T,S,Y,H,'},
        query_parts=(('named', 'out'), ('named', 'tmef'), ('named', 'city'), ('named', 'name'), ('named', 'tm'), ('named', 'lon'), ('named', 'lat'), ('named', 'range'), ('named', 'size'), ('named', 'wrn')),
        response_kind='image',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_fct_pstt',
        title='1. 영향예보 발표 현황(발표구역별 위험수준) 조회 / 1.1.1 폭염영향예보 기간 조회(발효시각 기준)',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_fct_pstt.php',
        parameters=('tmef1', 'tmef2', 'ifpar', 'help'),
        sample_params={'tmef1': '20210701', 'tmef2': '20210730', 'ifpar': 'hw', 'help': '1'},
        query_parts=(('named', 'tmef1'), ('named', 'tmef2'), ('named', 'ifpar'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_fct_pstt_2',
        title='1. 영향예보 발표 현황(발표구역별 위험수준) 조회 / 1.1.2 한파영향예보 기간 조회(발표시각 기준)',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_fct_pstt.php',
        parameters=('tmfc1', 'tmfc2', 'ifpar', 'help'),
        sample_params={'tmfc1': '20210101', 'tmfc2': '20210131', 'ifpar': 'cw', 'help': '1'},
        query_parts=(('named', 'tmfc1'), ('named', 'tmfc2'), ('named', 'ifpar'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_fct_pstt_3',
        title='1. 영향예보 발표 현황(발표구역별 위험수준) 조회 / 1.1.3 기간, 특보구역 조회(발효시각 기준)',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_fct_pstt.php',
        parameters=('tmef1', 'tmef2', 'ifarea', 'regid', 'help'),
        sample_params={'tmef1': '20210701', 'tmef2': '20210730', 'ifarea': '0', 'regid': 'L1050100', 'help': '1'},
        query_parts=(('named', 'tmef1'), ('named', 'tmef2'), ('named', 'ifarea'), ('named', 'regid'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_ilvl_zone_cnt',
        title='2. 영향예보 위험수준별 발표지역 수 조회 / 2.1.1 기간 설정',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_ilvl_zone_cnt.php',
        parameters=('help', 'tmfc1', 'tmfc2'),
        sample_params={'help': '1', 'tmfc1': '20210701', 'tmfc2': '20210730'},
        query_parts=(('named', 'help'), ('named', 'tmfc1'), ('named', 'tmfc2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_ilvl_zone_cnt_2',
        title='2. 영향예보 위험수준별 발표지역 수 조회 / 2.1.2 기준일 설정',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_ilvl_zone_cnt.php',
        parameters=('help', 'tmef1', 'tmef2'),
        sample_params={'help': '1', 'tmef1': '20210701', 'tmef2': '20210730'},
        query_parts=(('named', 'help'), ('named', 'tmef1'), ('named', 'tmef2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_ilvl_zone_cnt_3',
        title='2. 영향예보 위험수준별 발표지역 수 조회 / 2.1.3 기준일, 영향분야, 관서코드 설정',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_ilvl_zone_cnt.php',
        parameters=('help', 'tmef1', 'tmef2', 'ifarea', 'stn'),
        sample_params={'help': '1', 'tmef1': '20210701', 'tmef2': '20210730', 'ifarea': '0', 'stn': '108'},
        query_parts=(('named', 'help'), ('named', 'tmef1'), ('named', 'tmef2'), ('named', 'ifarea'), ('named', 'stn')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_ilvl_zone_cnt_4',
        title='2. 영향예보 위험수준별 발표지역 수 조회 / 2.1.4 기준일, 위험수준 설정',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_ilvl_zone_cnt.php',
        parameters=('help', 'tmef1', 'tmef2', 'ilvl'),
        sample_params={'help': '1', 'tmef1': '20210701', 'tmef2': '20210730', 'ilvl': '1'},
        query_parts=(('named', 'help'), ('named', 'tmef1'), ('named', 'tmef2'), ('named', 'ilvl')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_ilvl_dmap',
        title='3. 영향예보 위험수준 분포도 / 3.1.1 일 설정',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_ilvl_dmap.php',
        parameters=('tmfc',),
        sample_params={'tmfc': '20220601'},
        query_parts=(('named', 'tmfc'),),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_ilvl_dmap_2',
        title='3. 영향예보 위험수준 분포도 / 3.1.2 일, 관서코드 설정',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_ilvl_dmap.php',
        parameters=('tmfc', 'stn'),
        sample_params={'tmfc': '20220601', 'stn': '108'},
        query_parts=(('named', 'tmfc'), ('named', 'stn')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_ilvl_dmap_3',
        title='3. 영향예보 위험수준 분포도 / 3.1.3 일, 영향예보요소 설정',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_ilvl_dmap.php',
        parameters=('tmfc', 'ifpar'),
        sample_params={'tmfc': '20220601', 'ifpar': 'hw'},
        query_parts=(('named', 'tmfc'), ('named', 'ifpar')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ifs_ilvl_dmap_4',
        title='3. 영향예보 위험수준 분포도 / 3.1.4 일, 영향분야 설정',
        category_id=10,
        category_name='예특보',
        service_id=289,
        service_name='영향예보',
        path='/api/typ01/url/ifs_ilvl_dmap.php',
        parameters=('tmfc', 'ifarea'),
        sample_params={'tmfc': '20220601', 'ifarea': '1'},
        query_parts=(('named', 'tmfc'), ('named', 'ifarea')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='fcst_zone_info_service_get_fcst_zone_cd',
        title='1. 예보구역정보 조회서비스 / 1.1 예보구역코드조회',
        category_id=10,
        category_name='예특보',
        service_id=321,
        service_name='예·특보 구역정보',
        path='/api/typ02/openApi/FcstZoneInfoService/getFcstZoneCd',
        parameters=('pageNo', 'numOfRows', 'dataType', 'regId'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'regId': '11A00101'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'regId')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='fcst_zone_info_service_get_fcst_zone_cd_2',
        title='1. 예보구역정보 조회서비스 / 1.1 예보구역코드조회',
        category_id=10,
        category_name='예특보',
        service_id=321,
        service_name='예·특보 구역정보',
        path='/api/typ02/openApi/FcstZoneInfoService/getFcstZoneCd',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML®Id=11A00101'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='wethr_basic_info_service_get_wrn_zone_cd',
        title='2. 특보구역 조회 / 2.1 특보구역코드조회',
        category_id=10,
        category_name='예특보',
        service_id=321,
        service_name='예·특보 구역정보',
        path='/api/typ02/openApi/WethrBasicInfoService/getWrnZoneCd',
        parameters=('pageNo', 'numOfRows', 'dataType', 'korName'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'korName': ''},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'korName')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wrn_reg_aws',
        title='3. AWS 속한 특보구역 코드 조회 / 3.1 AWS가 속한 특보구역 코드',
        category_id=10,
        category_name='예특보',
        service_id=321,
        service_name='예·특보 구역정보',
        path='/api/typ01/url/wrn_reg_aws.php',
        parameters=('tm', 'disp', 'help'),
        sample_params={'tm': '', 'disp': '1', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='wrn_reg_aws2',
        title='3. AWS 속한 특보구역 코드 조회 / 3.2 AWS가 속한 특보구역 코드(특보구역명 포함)',
        category_id=10,
        category_name='예특보',
        service_id=321,
        service_name='예·특보 구역정보',
        path='/api/typ01/url/wrn_reg_aws2.php',
        parameters=('tm', 'disp', 'help'),
        sample_params={'tm': '', 'disp': '1', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'disp'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_syn1',
        title='1. GTS 지상(SYNOP) 조회 / 1.1 GTS 지상관측 조회(TAC)',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_syn1.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'stn': '47', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='gts_bufr_syn1',
        title='1. GTS 지상(SYNOP) 조회 / 1.2 GTS 지상관측 조회(BUFR자료를 TAC 형태로 변환)',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_bufr_syn1.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'stn': '47', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='gts_bufr_syn',
        title='1. GTS 지상(SYNOP) 조회 / 1.3 GTS 지상관측 조회(BUFR)',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_bufr_syn.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'stn': '47', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='gts_syn',
        title='1. GTS 지상(SYNOP) 조회 / 1.4 TAC+BUFR (TAC포맷)',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_syn.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'stn': '47', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='gts_ship1',
        title='2. GTS 선박(SHIP) 조회 / 2.1 TAC',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_ship1.php',
        parameters=('tm', 'dtm', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_bufr_ship',
        title='2. GTS 선박(SHIP) 조회 / 2.2 BUFR',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_bufr_ship.php',
        parameters=('tm', 'dtm', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_ship',
        title='2. GTS 선박(SHIP) 조회 / 2.3 TAC+BUFR:TAC포맷',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_ship.php',
        parameters=('tm', 'dtm', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_buoy1',
        title='3. GTS 부이(BUOY) 조회',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_buoy1.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '201607261200', 'dtm': '60', 'stn': '46', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_buoy2',
        title='3. GTS 부이(BUOY) 조회 / 3.2 TAC',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_buoy2.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '201607261200', 'dtm': '3', 'stn': '46', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_bufr_buoy',
        title='3. GTS 부이(BUOY) 조회 / 3.3 BUFR',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_bufr_buoy.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'stn': '', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_buoy',
        title='3. GTS 부이(BUOY) 조회 / 3.4 TAC+BUFR',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_buoy.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '3', 'stn': '', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_temp1',
        title='4. GTS 고층(TEMP) 조회 / 4.1 TAC',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_temp1.php',
        parameters=('tm', 'stn', 'pa', 'help'),
        sample_params={'tm': '202211301200', 'stn': '47', 'pa': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'pa'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_bufr_temp',
        title='4. GTS 고층(TEMP) 조회 / 4.2 BUFR',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_bufr_temp.php',
        parameters=('tm', 'stn', 'pa', 'help'),
        sample_params={'tm': '202211301200', 'stn': '47', 'pa': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'pa'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_temp',
        title='4. GTS 고층(TEMP) 조회 / 4.3 TAC+BUFR',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_temp.php',
        parameters=('tm', 'stn', 'pa', 'help'),
        sample_params={'tm': '202211301200', 'stn': '47', 'pa': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'pa'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_pilot',
        title='4. GTS 고층(TEMP) 조회',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_pilot.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_airep1',
        title='5. GTS AIREP 조회',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_airep1.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '60', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_metar_dec',
        title='6. GTS METAR 조회',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_metar_dec.php',
        parameters=('tm1', 'tm2', 'help'),
        sample_params={'tm1': '201704170000', 'tm2': '201704180000', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amdar_bufr',
        title='7. GTS AMDAR(항공기관측 기상자료) 조회 / 7.1.1 전체영역',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/cgi-bin/url/nph-amdar_bufr',
        parameters=('flag', 'tm'),
        sample_params={'flag': '0', 'tm': '2022062800'},
        query_parts=(('named', 'flag'), ('named', 'tm')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amdar_bufr_2',
        title='7. GTS AMDAR(항공기관측 기상자료) 조회 / 7.1.2 특정영역, 특정고도',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/cgi-bin/url/nph-amdar_bufr',
        parameters=('flag', 'tm', 'lon1', 'lat1', 'lon2', 'lat2', 'mode', 'pa'),
        sample_params={'flag': '0', 'tm': '2022062800', 'lon1': '100.5', 'lat1': '10.6', 'lon2': '140.8', 'lat2': '60.3', 'mode': '1', 'pa': '700'},
        query_parts=(('named', 'flag'), ('named', 'tm'), ('named', 'lon1'), ('named', 'lat1'), ('named', 'lon2'), ('named', 'lat2'), ('named', 'mode'), ('named', 'pa')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amdar_bufr_3',
        title='7. GTS AMDAR(항공기관측 기상자료) 조회 / 7.1.3 특정영역',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/cgi-bin/url/nph-amdar_bufr',
        parameters=('flag', 'tm', 'lon1', 'lat1', 'lon2', 'lat2', 'mode'),
        sample_params={'flag': '0', 'tm': '2022062800', 'lon1': '100.5', 'lat1': '10.6', 'lon2': '140.8', 'lat2': '60.3', 'mode': '1'},
        query_parts=(('named', 'flag'), ('named', 'tm'), ('named', 'lon1'), ('named', 'lat1'), ('named', 'lon2'), ('named', 'lat2'), ('named', 'mode')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amdar_bufr_4',
        title='7. GTS AMDAR(항공기관측 기상자료) 조회 / 7.1.4 특정항공기',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/cgi-bin/url/nph-amdar_bufr',
        parameters=('flag', 'tm', 'aircraft', 'fname'),
        sample_params={'flag': '1', 'tm': '2022062000', 'aircraft': 'TBYAO5RQ', 'fname': 'KARP_IUAX_2022062000.bfr'},
        query_parts=(('named', 'flag'), ('named', 'tm'), ('named', 'aircraft'), ('named', 'fname')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_cht_sfc',
        title='8. 분석일기도용 GTS 지상/해상자료 조회 / 8.1 TAC기반',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_cht_sfc.php',
        parameters=('tm', 'help'),
        sample_params={'tm': '202211301200', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_cht_sfc_tot',
        title='8. 분석일기도용 GTS 지상/해상자료 조회 / 8.2 TAC+BUFR (TAC포맷)',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_cht_sfc_tot.php',
        parameters=('tm', 'help'),
        sample_params={'tm': '202211301200', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_cht_syn',
        title='8. 분석일기도용 GTS 지상/해상자료 조회 / 8.3.1 TAC+BUFR (BUOY반영)',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_cht_syn.php',
        parameters=('tm', 'help'),
        sample_params={'tm': '202211301200', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_cht_syn_2',
        title='8. 분석일기도용 GTS 지상/해상자료 조회 / 8.3.2 TAC+BUFR (BUOY반영), 특정 영역만',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_cht_syn.php',
        parameters=('tm', 'lon1', 'lon2', 'lat1', 'lat2', 'help'),
        sample_params={'tm': '202211301200', 'lon1': '40', 'lon2': '180', 'lat1': '0', 'lat2': '80', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'lon1'), ('named', 'lon2'), ('named', 'lat1'), ('named', 'lat2'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_cht_temp',
        title='9. 분석일기도용 GTS 고층(TEMP) 조회 / 9.1 특정 영역 자료만 추출',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_cht_temp.php',
        parameters=('tm', 'stn', 'pa', 'lon1', 'lon2', 'lat1', 'lat2', 'help'),
        sample_params={'tm': '202211301200', 'stn': '', 'pa': '0', 'lon1': '40', 'lon2': '180', 'lat1': '0', 'lat2': '80', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'pa'), ('named', 'lon1'), ('named', 'lon2'), ('named', 'lat1'), ('named', 'lat2'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_cht_pilot',
        title='10. 분석일기도용 GTS 고층(PILOT) 조회',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ01/url/gts_cht_pilot.php',
        parameters=('tm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'stn': '0', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_info_service_get_buoy',
        title='11. 세계기상전문(GTS)_조회서비스 / 11.1 부이(BUOY) 조회',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ02/openApi/GtsInfoService/getBuoy',
        parameters=('numOfRows', 'pageNo', 'dataType', 'tm', 'stnId'),
        sample_params={'numOfRows': '10', 'pageNo': '1', 'dataType': 'XML', 'tm': '202109120000 ', 'stnId': '1300001'},
        query_parts=(('named', 'numOfRows'), ('named', 'pageNo'), ('named', 'dataType'), ('named', 'tm'), ('named', 'stnId')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_info_service_get_synop',
        title='11. 세계기상전문(GTS)_조회서비스 / 11.2 지상(SYNOP) 조회',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ02/openApi/GtsInfoService/getSynop',
        parameters=('numOfRows', 'pageNo', 'dataType', 'tm', 'stnId'),
        sample_params={'numOfRows': '10', 'pageNo': '1', 'dataType': 'XML', 'tm': '202109120000 ', 'stnId': '1366'},
        query_parts=(('named', 'numOfRows'), ('named', 'pageNo'), ('named', 'dataType'), ('named', 'tm'), ('named', 'stnId')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='gts_info_service_get_temp',
        title='11. 세계기상전문(GTS)_조회서비스 / 11.3 고층(TEMP) 조회',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        path='/api/typ02/openApi/GtsInfoService/getTemp',
        parameters=('numOfRows', 'pageNo', 'dataType', 'tm', 'stnId'),
        sample_params={'numOfRows': '10', 'pageNo': '1', 'dataType': 'XML', 'tm': '202109121200 ', 'stnId': '48839'},
        query_parts=(('named', 'numOfRows'), ('named', 'pageNo'), ('named', 'dataType'), ('named', 'tm'), ('named', 'stnId')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='stn_gts1',
        title='1. GTS 지점정보 / 1.1 GTS 지점정보 조회',
        category_id=12,
        category_name='세계기상',
        service_id=322,
        service_name='GTS 지점정보',
        path='/api/typ01/url/stn_gts1.php',
        parameters=('tm', 'ra', 'stn', 'upp', 'mode'),
        sample_params={'tm': '202211301200', 'ra': '', 'stn': '', 'upp': '0', 'mode': '1'},
        query_parts=(('named', 'tm'), ('named', 'ra'), ('named', 'stn'), ('named', 'upp'), ('named', 'mode')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='gts_info_service_get_gts_stn',
        title='2. 세계기상전문(GTS) 국가별지점 조회서비스 / 2.1 GTS 지점조회',
        category_id=12,
        category_name='세계기상',
        service_id=322,
        service_name='GTS 지점정보',
        path='/api/typ02/openApi/GtsInfoService/getGtsStn',
        parameters=('numOfRows', 'pageNo', 'dataType', 'cc', 'category'),
        sample_params={'numOfRows': '10', 'pageNo': '1', 'dataType': 'XML', 'cc': '1001', 'category': 'temp'},
        query_parts=(('named', 'numOfRows'), ('named', 'pageNo'), ('named', 'dataType'), ('named', 'cc'), ('named', 'category')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoh_data',
        title='1. 전세계 지상관측(시간자료): 1901년 ~ 2022년 / 1.1.1 여러 지점',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoh_data.php',
        parameters=('tm', 'stns'),
        sample_params={'tm': '202208141200', 'stns': '47108099999,47159099999'},
        query_parts=(('named', 'tm'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoh_data_2',
        title='1. 전세계 지상관측(시간자료): 1901년 ~ 2022년 / 1.1.2 시간 구간',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoh_data.php',
        parameters=('tm1', 'tm2', 'stns'),
        sample_params={'tm1': '202208140600', 'tm2': '202208141200', 'stns': '47108099999,47159099999'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoh_file',
        title='1. 전세계 지상관측(시간자료): 1901년 ~ 2022년 / 1.2 1개 지점의 해당 연도',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoh_file.php',
        parameters=('YY', 'stn'),
        sample_params={'YY': '2022', 'stn': '47108099999'},
        query_parts=(('named', 'YY'), ('named', 'stn')),
        response_kind='file',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoh_list',
        title='1. 전세계 지상관측(시간자료): 1901년 ~ 2022년 / 1.3 해당 연도의 파일 목록',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoh_list.php',
        parameters=('YY',),
        sample_params={'YY': '2022'},
        query_parts=(('named', 'YY'),),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsod_data',
        title='2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.1.1 여러 지점',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsod_data.php',
        parameters=('tm', 'stns'),
        sample_params={'tm': '20220814', 'stns': '47108099999,47159099999'},
        query_parts=(('named', 'tm'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsod_data_2',
        title='2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.1.2 시간 구간',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsod_data.php',
        parameters=('tm1', 'tm2', 'stns'),
        sample_params={'tm1': '20220812', 'tm2': '20220814', 'stns': '47108099999,47159099999'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsod_data_3',
        title='2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.1.3 임의 영역내',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsod_data.php',
        parameters=('tm', 'lon1', 'lon2', 'lat1', 'lat2'),
        sample_params={'tm': '20220814', 'lon1': '125', 'lon2': '130', 'lat1': '32', 'lat2': '38'},
        query_parts=(('named', 'tm'), ('named', 'lon1'), ('named', 'lon2'), ('named', 'lat1'), ('named', 'lat2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsod_file',
        title='2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.2 1개 지점의 해당 연도',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsod_file.php',
        parameters=('YY', 'stn'),
        sample_params={'YY': '2022', 'stn': '47108099999'},
        query_parts=(('named', 'YY'), ('named', 'stn')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsod_list',
        title='2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.3 해당 연도의 파일 목록',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsod_list.php',
        parameters=('YY',),
        sample_params={'YY': '2022'},
        query_parts=(('named', 'YY'),),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsom_data',
        title='3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.1.1 여러 지점',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsom_data.php',
        parameters=('tm', 'stns'),
        sample_params={'tm': '202208', 'stns': 'KSM00047108,KSM00047159'},
        query_parts=(('named', 'tm'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsom_data_2',
        title='3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.1.2 시간 구간',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsom_data.php',
        parameters=('tm1', 'tm2', 'stns'),
        sample_params={'tm1': '202201', 'tm2': '202208', 'stns': 'KSM00047108,KSM00047159'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsom_data_3',
        title='3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.1.3 임의 영역내',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsom_data.php',
        parameters=('tm', 'lon1', 'lon2', 'lat1', 'lat2'),
        sample_params={'tm': '202208', 'lon1': '125', 'lon2': '130', 'lat1': '32', 'lat2': '38'},
        query_parts=(('named', 'tm'), ('named', 'lon1'), ('named', 'lon2'), ('named', 'lat1'), ('named', 'lat2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsom_file',
        title='3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.2 1개 지점의 전체 자료',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsom_file.php',
        parameters=('stn',),
        sample_params={'stn': 'KSM00047108'},
        query_parts=(('named', 'stn'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsom_list',
        title='3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.3 파일 목록',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsom_list.php',
        parameters=(),
        sample_params={},
        query_parts=(),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoy_data',
        title='4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.1.1 여러 지점',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoy_data.php',
        parameters=('tm', 'stns'),
        sample_params={'tm': '2015', 'stns': 'KSM00047108,KSM00047159'},
        query_parts=(('named', 'tm'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoy_data_2',
        title='4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.1.2 시간 구간',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoy_data.php',
        parameters=('tm1', 'tm2', 'stns'),
        sample_params={'tm1': '2010', 'tm2': '2022', 'stns': 'KSM00047108,KSM00047159'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoy_data_3',
        title='4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.1.3 임의 영역내',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoy_data.php',
        parameters=('tm', 'lon1', 'lon2', 'lat1', 'lat2'),
        sample_params={'tm': '2015', 'lon1': '125', 'lon2': '130', 'lat1': '32', 'lat2': '38'},
        query_parts=(('named', 'tm'), ('named', 'lon1'), ('named', 'lon2'), ('named', 'lat1'), ('named', 'lat2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoy_file',
        title='4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.2 1개 지점의 전체 자료',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoy_file.php',
        parameters=('stn',),
        sample_params={'stn': 'KSM00047108'},
        query_parts=(('named', 'stn'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsoy_list',
        title='4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.3 파일 목록',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsoy_list.php',
        parameters=(),
        sample_params={},
        query_parts=(),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_upp_data',
        title='5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.1.1 여러 지점',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_upp_data.php',
        parameters=('tm', 'stns'),
        sample_params={'tm': '202208141200', 'stns': 'KSM00047122,KSM00047169'},
        query_parts=(('named', 'tm'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_upp_data_2',
        title='5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.1.2 시간 구간',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_upp_data.php',
        parameters=('tm1', 'tm2', 'stns'),
        sample_params={'tm1': '202208140000', 'tm2': '202208141200', 'stns': 'KSM00047122,KSM00047169'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_upp_data_3',
        title='5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.1.3 임의 영역내',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_upp_data.php',
        parameters=('tm', 'lon1', 'lon2', 'lat1', 'lat2'),
        sample_params={'tm': '202208141200', 'lon1': '125', 'lon2': '130', 'lat1': '32', 'lat2': '38'},
        query_parts=(('named', 'tm'), ('named', 'lon1'), ('named', 'lon2'), ('named', 'lat1'), ('named', 'lat2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_upp_file',
        title='5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.2 1개 지점의 전체 자료',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_upp_file.php',
        parameters=('stn',),
        sample_params={'stn': 'KSM00047102'},
        query_parts=(('named', 'stn'),),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_upp_list',
        title='5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.3 파일 목록',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_upp_list.php',
        parameters=(),
        sample_params={},
        query_parts=(),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsea_data',
        title='6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.1.1 여러 지점',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsea_data.php',
        parameters=('tm', 'stns'),
        sample_params={'tm': '202208141200', 'stns': '2200101,2200107'},
        query_parts=(('named', 'tm'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsea_data_2',
        title='6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.1.2 시간 구간',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsea_data.php',
        parameters=('tm1', 'tm2', 'stns'),
        sample_params={'tm1': '202208140600', 'tm2': '202208141200', 'stns': '2200101,2200107'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stns')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsea_data_3',
        title='6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.1.3 임의 영역내',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsea_data.php',
        parameters=('tm1', 'tm2', 'lon1', 'lon2', 'lat1', 'lat2'),
        sample_params={'tm1': '202208140600', 'tm2': '202208141200', 'lon1': '120', 'lon2': '140', 'lat1': '20', 'lat2': '38'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'lon1'), ('named', 'lon2'), ('named', 'lat1'), ('named', 'lat2')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsea_file',
        title='6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.2 해당 영역의 해당 년월자료',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsea_file.php',
        parameters=('YM', 'file'),
        sample_params={'YM': '202208', 'file': 'gsea_202208_30_100_20_110.csv'},
        query_parts=(('named', 'YM'), ('named', 'file')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='ncei_gsea_list',
        title='6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.3 해당 연월의 파일 목록',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        path='/api/typ01/url/ncei_gsea_list.php',
        parameters=('YM',),
        sample_params={'YM': '202208'},
        query_parts=(('named', 'YM'),),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amm_iwxxm_service_get_metar',
        title='1. 항공기상전문 조회 / 1.1 METAR/SPECI조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/AmmIwxxmService/getMetar',
        parameters=('pageNo', 'numOfRows', 'dataType', 'icao'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'icao': 'RKSI'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'icao')),
        response_kind='structured',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='air_metar_dec',
        title='2. 기상청 METAR 해독자료 / 2.1 기상청 METAR',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ01/url/air_metar_dec.php',
        parameters=('tm', 'org', 'help'),
        sample_params={'tm': '202211301200', 'org': 'K', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'org'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_getr_air_stn_lst_tbl',
        title='3. 항공 지상기상연보 조회 / 3.1 항공기상관측지점일람표조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getrAirStnLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_air_stn_info',
        title='3. 항공 지상기상연보 조회 / 3.2 요소별항공관측지점정보조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getAirStnInfo',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2017', 'station': '128'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_air_stn_info2',
        title='3. 항공 지상기상연보 조회 / 3.3 요소별항공관측지점정보(2)조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getAirStnInfo2',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2017', 'station': '128'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_air_stn_info3',
        title='3. 항공 지상기상연보 조회 / 3.4 요소별항공관측지점정보(3)조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getAirStnInfo3',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'station': '128'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_sfc_stn_lst_tbl',
        title='3. 항공 지상기상연보 조회 / 3.5 지상관측지점일람표조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getSfcStnLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_yearly_info_service_get_note',
        title='3. 항공 지상기상연보 조회 / 3.6 일러두기조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcYearlyInfoService/getNote',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_mtly_info_service_get_daily_air_data',
        title='4. 항공 지상기상월보 조회 / 4.1 일별항공기상자료조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcMtlyInfoService/getDailyAirData',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month', 'station'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09', 'station': '92'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month'), ('named', 'station')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_mtly_info_service_getr_air_stn_lst_tbl',
        title='4. 항공 지상기상월보 조회 / 4.2 항공기상관측지점일람표조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcMtlyInfoService/getrAirStnLstTbl',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='sfc_mtly_info_service_get_air_note',
        title='4. 항공 지상기상월보 조회 / 4.3 항공기상관측일러두기조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ02/openApi/SfcMtlyInfoService/getAirNote',
        parameters=('pageNo', 'numOfRows', 'dataType', 'year', 'month'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'year': '2016', 'month': '09'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'year'), ('named', 'month')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='kma_air_tm',
        title='5. 항공통계자료 조회',
        category_id=14,
        category_name='항공기상',
        service_id=257,
        service_name='항공기상관측(METAR)',
        path='/api/typ01/url/kma_air_tm.php',
        parameters=('tm1', 'tm2', 'stn', 'help'),
        sample_params={'tm1': '202211301200', 'tm2': '202212011200', 'stn': '', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amos',
        title='1. 기상청 AMOS 매분자료 조회',
        category_id=14,
        category_name='항공기상',
        service_id=259,
        service_name='공항기상관측(AMOS)',
        path='/api/typ01/url/amos.php',
        parameters=('tm', 'dtm', 'stn', 'help'),
        sample_params={'tm': '202211301200', 'dtm': '60', 'stn': '', 'help': '1'},
        query_parts=(('named', 'tm'), ('named', 'dtm'), ('named', 'stn'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='air_info_service_get_air_info',
        title='1. 국내 공항 이륙예보 조회 / 1.1 국내 공항 이륙예보 조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AirInfoService/getAirInfo',
        parameters=('numOfRows', 'pageNo', 'dataType', 'fctm', 'icaoCode'),
        sample_params={'numOfRows': '10', 'pageNo': '1', 'dataType': 'XML', 'fctm': '202109120000', 'icaoCode': 'RKJB'},
        query_parts=(('named', 'numOfRows'), ('named', 'pageNo'), ('named', 'dataType'), ('named', 'fctm'), ('named', 'icaoCode')),
        response_kind='structured',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='amm_iwxxm_service_get_taf',
        title='2. 항공기상예·특보전문 조회 / 2.1 TAF조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AmmIwxxmService/getTaf',
        parameters=('pageNo', 'numOfRows', 'dataType', 'icao'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'icao': 'RKSI'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'icao')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amm_iwxxm_service_get_sigmet',
        title='2. 항공기상예·특보전문 조회 / 2.2 SIGMET 조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AmmIwxxmService/getSigmet',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amm_iwxxm_service_get_airmet',
        title='2. 항공기상예·특보전문 조회 / 2.3 AIRMET 조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AmmIwxxmService/getAirmet',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aftn_amm_service_get_metar',
        title='3. 세계공항 항공기상전문 조회서비스 / 3.1 METAR/SPECI조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AftnAmmService/getMetar',
        parameters=('pageNo', 'numOfRows', 'dataType', 'icao'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'icao': 'ZMUB'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'icao')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aftn_amm_service_get_sigmet',
        title='3. 세계공항 항공기상전문 조회서비스 / 3.2 SIGMET조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AftnAmmService/getSigmet',
        parameters=('pageNo', 'numOfRows', 'dataType', 'icao'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'icao': 'ZMUB'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'icao')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='aftn_amm_service_get_taf',
        title='3. 세계공항 항공기상전문 조회서비스 / 3.3 TAF조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AftnAmmService/getTaf',
        parameters=('pageNo', 'numOfRows', 'dataType', 'icao'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'icao': 'ZMUB'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'icao')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amm_service_get_taf',
        title='4. 항공기상전문 조회서비스 / 4.1 TAF조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AmmService/getTaf',
        parameters=('pageNo', 'numOfRows', 'dataType', 'icao'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML', 'icao': 'RKSI'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType'), ('named', 'icao')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amm_service_get_airmet',
        title='4. 항공기상전문 조회서비스 / 4.2 AIRMET조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AmmService/getAirmet',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amm_service_get_sigmet',
        title='4. 항공기상전문 조회서비스 / 4.3 SIGMET조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AmmService/getSigmet',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amm_service_get_warning',
        title='4. 항공기상전문 조회서비스 / 4.4 공항경보조회',
        category_id=14,
        category_name='항공기상',
        service_id=260,
        service_name='공항예·특보',
        path='/api/typ02/openApi/AmmService/getWarning',
        parameters=('pageNo', 'numOfRows', 'dataType'),
        sample_params={'pageNo': '1', 'numOfRows': '10', 'dataType': 'XML'},
        query_parts=(('named', 'pageNo'), ('named', 'numOfRows'), ('named', 'dataType')),
        response_kind='structured',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amdar_kma',
        title='1. 국내 AMDAR 자료 조회',
        category_id=14,
        category_name='항공기상',
        service_id=262,
        service_name='AMDAR 관측',
        path='/api/typ01/url/amdar_kma.php',
        parameters=('tm1', 'tm2', 'st', 'help'),
        sample_params={'tm1': '201608011230', 'tm2': '201608021020', 'st': 'E', 'help': '1'},
        query_parts=(('named', 'tm1'), ('named', 'tm2'), ('named', 'st'), ('named', 'help')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='air_port_service_get_air_port',
        title='1. 국내공항 기상정보 조회 / 1.1 국내 공항기상 조회 서비스',
        category_id=14,
        category_name='항공기상',
        service_id=933,
        service_name='공항기상정보',
        path='/api/typ02/openApi/AirPortService/getAirPort',
        parameters=('numOfRows', 'pageNo', 'dataType', 'base_date', 'base_time', 'airPortCd'),
        sample_params={'numOfRows': '10', 'pageNo': '1', 'dataType': 'XML', 'base_date': '20230425', 'base_time': '1700', 'airPortCd': 'RKSI'},
        query_parts=(('named', 'numOfRows'), ('named', 'pageNo'), ('named', 'dataType'), ('named', 'base_date'), ('named', 'base_time'), ('named', 'airPortCd')),
        response_kind='structured',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='amo_sigwx',
        title='1. 저고도 중요기상예보 조회서비스 / 1.1 저고도 중요기상정보(SIGWX) 조회',
        category_id=14,
        category_name='항공기상',
        service_id=1043,
        service_name='저고도 기상지원',
        path='/api/typ01/url/amo_sigwx.php',
        parameters=('tmfc',),
        sample_params={'tmfc': '2024040405'},
        query_parts=(('named', 'tmfc'),),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
    ApiHubEndpointSpec(
        name='amo_wintem',
        title='2. 저고도 한반도 WINTEM(바람기온) 조회서비스 / 2.1 저고도 한반도 WINTEM(바람기온) 조회',
        category_id=14,
        category_name='항공기상',
        service_id=1043,
        service_name='저고도 기상지원',
        path='/api/typ01/url/amo_wintem.php',
        parameters=('tmfc', 'ef', 'ht'),
        sample_params={'tmfc': '2024040400', 'ef': '06', 'ht': '020'},
        query_parts=(('named', 'tmfc'), ('named', 'ef'), ('named', 'ht')),
        response_kind='text',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='amo_nwp_file_down',
        title='3. 저고도 난류예측자료 다운로드 / 3.1 저고도 난류예측자료 다운로드(NetCDF)',
        category_id=14,
        category_name='항공기상',
        service_id=1043,
        service_name='저고도 기상지원',
        path='/api/typ01/url/amo_nwp_file_down.php',
        parameters=('tmfc', 'ef'),
        sample_params={'tmfc': '2024040500', 'ef': '06'},
        query_parts=(('named', 'tmfc'), ('named', 'ef')),
        response_kind='file',
        source='apiList.do',
    ),
    ApiHubEndpointSpec(
        name='lidar',
        title='1. 라이다(LIDAR) 고도별 수평바람장 조회서비스',
        category_id=14,
        category_name='항공기상',
        service_id=10655,
        service_name='LIDAR 관측자료',
        path='/api/typ01/url/lidar.php',
        parameters=('tm', 'stn', 'var', 'altitude'),
        sample_params={'tm': '202601081000', 'stn': 'cju', 'var': 'hwind', 'altitude': '300'},
        query_parts=(('named', 'tm'), ('named', 'stn'), ('named', 'var'), ('named', 'altitude')),
        response_kind='text',
        source='apiList.do, generateAPIUrl.do',
    ),
)


APIHUB_ATTACHMENTS: tuple[ApiHubAttachment, ...] = (
    ApiHubAttachment(
        title='국제기상전보식(2012)',
        url='/getAttachFile.do?fileName=WMO_Codes.pdf',
        filename='WMO_Codes.pdf',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        kind='reference',
    ),
    ApiHubAttachment(
        title='현상코드(국내식)',
        url='/getAttachFile.do?fileName=%ED%98%84%EC%83%81%EC%BD%94%EB%93%9C(%EA%B5%AD%EB%82%B4%EC%8B%9D).pdf',
        filename='현상코드(국내식).pdf',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        kind='reference',
    ),
    ApiHubAttachment(
        title='지면코드(2016.7.1. 관측 종료)',
        url='/getAttachFile.do?fileName=%EC%A7%80%EB%A9%B4%EC%BD%94%EB%93%9C(2016.7.1.%20%EA%B4%80%EC%B8%A1%20%EC%A2%85%EB%A3%8C).pdf',
        filename='지면코드(2016.7.1. 관측 종료).pdf',
        category_id=2,
        category_name='지상관측',
        service_id=238,
        service_name='종관기상관측(ASOS)',
        kind='reference',
    ),
    ApiHubAttachment(
        title='MAP_CODE',
        url='/getAttachFile.do?fileName=MAP_CODE.txt',
        filename='MAP_CODE.txt',
        category_id=2,
        category_name='지상관측',
        service_id=248,
        service_name='AWS 객관분석',
        kind='data',
    ),
    ApiHubAttachment(
        title='관측변수코드(obs) 목록',
        url='/getAttachFile.do?fileName=sfc_obs_list.pdf',
        filename='sfc_obs_list.pdf',
        category_id=2,
        category_name='지상관측',
        service_id=248,
        service_name='AWS 객관분석',
        kind='reference',
    ),
    ApiHubAttachment(
        title='STN_CODE_API',
        url='/getAttachFile.do?fileName=stn_code_api.txt',
        filename='stn_code_api.txt',
        category_id=2,
        category_name='지상관측',
        service_id=248,
        service_name='AWS 객관분석',
        kind='data',
    ),
    ApiHubAttachment(
        title='계절관측 코드',
        url='/getAttachFile.do?fileName=SSN_ID.pdf',
        filename='SSN_ID.pdf',
        category_id=2,
        category_name='지상관측',
        service_id=926,
        service_name='계절관측',
        kind='reference',
    ),
    ApiHubAttachment(
        title='계절현상 코드',
        url='/getAttachFile.do?fileName=SSN_MD.pdf',
        filename='SSN_MD.pdf',
        category_id=2,
        category_name='지상관측',
        service_id=926,
        service_name='계절관측',
        kind='reference',
    ),
    ApiHubAttachment(
        title='기상청 WindProfiler 파일 포멧',
        url='/getAttachFile.do?fileName=kma_wpf_file_format.pdf',
        filename='kma_wpf_file_format.pdf',
        category_id=4,
        category_name='고층관측',
        service_id=255,
        service_name='연직바람관측',
        kind='format',
    ),
    ApiHubAttachment(
        title='레이더 합성자료(500m해상도) 포맷정보',
        url='/getAttachFile.do?fileName=%EB%A0%88%EC%9D%B4%EB%8D%94%20%ED%95%A9%EC%84%B1%EC%9E%90%EB%A3%8C(500m%20%ED%95%B4%EC%83%81%EB%8F%84)%20%ED%8F%AC%EB%A7%B7%EC%A0%95%EB%B3%B4.pdf',
        filename='레이더 합성자료(500m 해상도) 포맷정보.pdf',
        category_id=5,
        category_name='레이더',
        service_id=265,
        service_name='레이더 강수량(HSR)',
        kind='format',
    ),
    ApiHubAttachment(
        title='레이더 합성자료 포맷 정보',
        url='/getAttachFile.do?fileName=%EB%A0%88%EC%9D%B4%EB%8D%94%20%ED%95%A9%EC%84%B1%EC%9E%90%EB%A3%8C%20%ED%8F%AC%EB%A7%B7%20%EC%A0%95%EB%B3%B4.pdf',
        filename='레이더 합성자료 포맷 정보.pdf',
        category_id=5,
        category_name='레이더',
        service_id=266,
        service_name='레이더 강수량',
        kind='format',
    ),
    ApiHubAttachment(
        title='신 낙뢰관측자료(2015.04.01 이후)',
        url='/getAttachFile.do?fileName=new_lgt_data_format.pdf',
        filename='new_lgt_data_format.pdf',
        category_id=5,
        category_name='레이더',
        service_id=264,
        service_name='낙뢰관측',
        kind='format',
    ),
    ApiHubAttachment(
        title='자주하는 질문(FAQ)',
        url='/getAttachFile.do?fileName=GK2A_FAQ.pdf',
        filename='GK2A_FAQ.pdf',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        kind='reference',
    ),
    ApiHubAttachment(
        title='투영법, 기준점',
        url='/getAttachFile.do?fileName=map_info.pdf',
        filename='map_info.pdf',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        kind='reference',
    ),
    ApiHubAttachment(
        title='산불위험도 도움말(pdf) (API에서는 한반도영역만 제공) ※ 산불위험도 데이터는 `22.3.14. 이후부터 데이터 보유',
        url='/getAttachFile.do?fileName=GK2A_Fire%20Risk%20Product.pdf',
        filename='GK2A_Fire Risk Product.pdf',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        kind='reference',
    ),
    ApiHubAttachment(
        title='GK2A 레벨1',
        url='/getAttachFile.do?fileName=gk2a.csv',
        filename='gk2a.csv',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        kind='data',
    ),
    ApiHubAttachment(
        title='위성자료 기상산출물 경량화 조회 활용가이드',
        url='/getAttachFile.do?fileName=9.%EC%9C%84%EC%84%B1%EC%9E%90%EB%A3%8C%20%EA%B8%B0%EC%83%81%EC%82%B0%EC%B6%9C%EB%AC%BC%20%EA%B2%BD%EB%9F%89%ED%99%94%20%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4%20API%20%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C(241008).docx',
        filename='9.위성자료 기상산출물 경량화 조회서비스 API 활용가이드(241008).docx',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        kind='reference',
    ),
    ApiHubAttachment(
        title='위성자료 기상산출물 경량화 조회 격자 위경도 (행정구역코드)',
        url='/getAttachFile.do?fileName=9.%EC%9C%84%EC%84%B1%EC%9E%90%EB%A3%8C%20%EA%B8%B0%EC%83%81%EC%82%B0%EC%B6%9C%EB%AC%BC%20%EA%B2%BD%EB%9F%89%ED%99%94%20%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4%20API%20%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C_%EA%B2%A9%EC%9E%90_%EC%9C%84%EA%B2%BD%EB%8F%84(240715).xlsx',
        filename='9.위성자료 기상산출물 경량화 조회서비스 API 활용가이드_격자_위경도(240715).xlsx',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        kind='data',
    ),
    ApiHubAttachment(
        title='위성자료 기본관측자료 경량화 조회 활용가이드',
        url='/getAttachFile.do?fileName=8.%EC%9C%84%EC%84%B1%EC%9E%90%EB%A3%8C%20%EA%B8%B0%EB%B3%B8%20%EA%B4%80%EC%B8%A1%EC%9E%90%EB%A3%8C%20%EA%B2%BD%EB%9F%89%ED%99%94%20%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4%20API%20%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C.docx',
        filename='8.위성자료 기본 관측자료 경량화 조회서비스 API 활용가이드.docx',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        kind='reference',
    ),
    ApiHubAttachment(
        title='위성자료 기본관측자료 경량화 조회 격자 위경도 (행정구역코드)',
        url='/getAttachFile.do?fileName=8.%EC%9C%84%EC%84%B1%EC%9E%90%EB%A3%8C%20%EA%B8%B0%EB%B3%B8%20%EA%B4%80%EC%B8%A1%EC%9E%90%EB%A3%8C%20%EA%B2%BD%EB%9F%89%ED%99%94%20%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4%20API%20%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C_%EA%B2%A9%EC%9E%90_%EC%9C%84%EA%B2%BD%EB%8F%84(240715).xlsx',
        filename='8.위성자료 기본 관측자료 경량화 조회서비스 API 활용가이드_격자_위경도(240715).xlsx',
        category_id=6,
        category_name='위성',
        service_id=271,
        service_name='천리안 2A호',
        kind='data',
    ),
    ApiHubAttachment(
        title='태풍 베스트트랙 설명자료',
        url='/getAttachFile.do?fileName=(202311)%EB%B2%A0%EC%8A%A4%ED%8A%B8%ED%8A%B8%EB%9E%99_%EC%84%A4%EB%AA%85%EC%9E%90%EB%A3%8C.pdf',
        filename='(202311)베스트트랙_설명자료.pdf',
        category_id=8,
        category_name='태풍',
        service_id=1000,
        service_name='태풍 베스트트랙',
        kind='reference',
    ),
    ApiHubAttachment(
        title='수치모델 GRIB 변수 코드 등',
        url='/getAttachFile.do?fileName=nwp_grib_guidance.pdf',
        filename='nwp_grib_guidance.pdf',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='KIM 지역 및 국지 조회변수 코드',
        url='/getAttachFile.do?fileName=%ED%95%9C%EA%B5%AD%ED%98%95%20%EC%88%98%EC%B9%98%EB%AA%A8%EB%8D%B8(KIM)%EC%A7%80%EC%97%AD%20%EB%B0%8F%20%EA%B5%AD%EC%A7%80%20%EC%A1%B0%ED%9A%8C%EB%B3%80%EC%88%98%20%EB%A6%AC%EC%8A%A4%ED%8A%B8.pdf',
        filename='한국형 수치모델(KIM)지역 및 국지 조회변수 리스트.pdf',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='한국형 수치모델(KIM) 12km(NE36)변수',
        url='/getAttachFile.do?fileName=211108_kimg_varn.pdf',
        filename='211108_kimg_varn.pdf',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='한국형 수치모델(KIM) 8km(NE57)변수',
        url='/getAttachFile.do?fileName=251114_kimg_varn_8km.pdf',
        filename='251114_kimg_varn_8km.pdf',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='수치모델 변경내용(12, 8km)',
        url='/getAttachFile.do?fileName=KIM-%EC%A0%84%EA%B5%AC%EC%88%98%EC%B9%98%EB%AA%A8%EB%8D%B8%EB%B3%80%EA%B2%BD%EC%95%88%EB%82%B4.xlsx',
        filename='KIM-전구수치모델변경안내.xlsx',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='data',
    ),
    ApiHubAttachment(
        title='연근해 해구도',
        url='/getAttachFile.do?fileName=%EC%97%B0%EA%B7%BC%ED%95%B4%20%ED%95%B4%EA%B5%AC%EB%8F%84.pdf',
        filename='연근해 해구도.pdf',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='해구별 위경도 정보',
        url='/getAttachFile.do?fileName=%ED%95%B4%EA%B5%AC%EB%B3%84%20%EC%9C%84%EA%B2%BD%EB%8F%84%20%EC%A0%95%EB%B3%B4.pdf',
        filename='해구별 위경도 정보.pdf',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='통합모델',
        url='/getAttachFile.do?fileName=um_var_inf.pdf',
        filename='um_var_inf.pdf',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='앙상블통합모델',
        url='/getAttachFile.do?fileName=umge_var_inf.pdf',
        filename='umge_var_inf.pdf',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='행정구역코드 격자 정보',
        url='/getAttachFile.do?fileName=(UM)%20%EC%A7%80%EC%97%AD%C2%B7%EA%B5%AD%EC%A7%80%EC%98%88%EB%B3%B4%EB%AA%A8%EB%8D%B8%20%ED%96%89%EC%A0%95%EA%B5%AC%EC%97%AD%EC%BD%94%EB%93%9C%20%EA%B2%A9%EC%9E%90_%EC%9C%84%EA%B2%BD%EB%8F%84(240715).xlsx',
        filename='(UM) 지역·국지예보모델 행정구역코드 격자_위경도(240715).xlsx',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='data',
    ),
    ApiHubAttachment(
        title='API 활용가이드',
        url='/getAttachFile.do?fileName=%EC%88%98%EC%B9%98%EB%AA%A8%EB%8D%B8%EC%9E%90%EB%A3%8C_%EA%B2%BD%EB%9F%89%ED%99%94_%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4_%EC%98%A4%ED%94%88API%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C.docx',
        filename='수치모델자료_경량화_조회서비스_오픈API활용가이드.docx',
        category_id=9,
        category_name='수치모델',
        service_id=278,
        service_name='수치예보모델',
        kind='reference',
    ),
    ApiHubAttachment(
        title='그래픽 API 활용 예제',
        url='/getAttachFile.do?fileName=main.txt',
        filename='main.txt',
        category_id=9,
        category_name='수치모델',
        service_id=285,
        service_name='수치모델 그래픽',
        kind='sample',
    ),
    ApiHubAttachment(
        title='동네예보 격자영역 정보',
        url='/getAttachFile.do?fileName=(20240305)%EB%8F%99%EB%84%A4%EC%98%88%EB%B3%B4%20%EA%B2%A9%EC%9E%90%EC%98%81%EC%97%AD%20%EC%A0%95%EB%B3%B4.pdf',
        filename='(20240305)동네예보 격자영역 정보.pdf',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        kind='reference',
    ),
    ApiHubAttachment(
        title='단기예보 예보기간 확대에 따른 변경사항',
        url='/getAttachFile.do?fileName=(20241128)%EB%8B%A8%EA%B8%B0%EC%98%88%EB%B3%B4%20%EC%84%9C%EB%B9%84%EC%8A%A4%20%EA%B0%9C%EC%84%A0%EC%97%90%20%EB%94%B0%EB%A5%B8%20API%20%EB%B3%80%EA%B2%BD%EC%82%AC%ED%95%AD.pdf',
        filename='(20241128)단기예보 서비스 개선에 따른 API 변경사항.pdf',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        kind='reference',
    ),
    ApiHubAttachment(
        title='동네예보 통보문 조회서비스 API 활용가이드',
        url='/getAttachFile.do?fileName=%EB%8F%99%EB%84%A4%EC%98%88%EB%B3%B4%20%ED%86%B5%EB%B3%B4%EB%AC%B8%20%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4_API%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C_241128.docx',
        filename='동네예보 통보문 조회서비스_API활용가이드_241128.docx',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        kind='reference',
    ),
    ApiHubAttachment(
        title='동네예보 통보문 조회서비스 지점목록',
        url='/getAttachFile.do?fileName=(20260324)%EB%8F%99%EB%84%A4%EC%98%88%EB%B3%B4%ED%86%B5%EB%B3%B4%EB%AC%B8%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4_API%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C_%EC%A7%80%EC%A0%90%EB%AA%A9%EB%A1%9D.xlsx',
        filename='(20260324)동네예보통보문조회서비스_API활용가이드_지점목록.xlsx',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        kind='data',
    ),
    ApiHubAttachment(
        title='동네예보 지점 좌표(위경도)',
        url='/getAttachFile.do?fileName=%EB%8F%99%EB%84%A4%EC%98%88%EB%B3%B4%EC%A7%80%EC%A0%90%EC%A2%8C%ED%91%9C(%EC%9C%84%EA%B2%BD%EB%8F%84)_202601.xlsx',
        filename='동네예보지점좌표(위경도)_202601.xlsx',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        kind='data',
    ),
    ApiHubAttachment(
        title='API 활용가이드',
        url='/getAttachFile.do?fileName=%EB%8B%A8%EA%B8%B0%EC%98%88%EB%B3%B4%20%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4_API%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C_241128.docx',
        filename='단기예보 조회서비스_API활용가이드_241128.docx',
        category_id=10,
        category_name='예특보',
        service_id=286,
        service_name='단기예보',
        kind='reference',
    ),
    ApiHubAttachment(
        title='중기예보 조회서비스_오픈API활용가이드',
        url='/getAttachFile.do?fileName=%EC%A4%91%EA%B8%B0%EC%98%88%EB%B3%B4%20%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4_%EC%98%A4%ED%94%88API%ED%99%9C%EC%9A%A9%EA%B0%80%EC%9D%B4%EB%93%9C.zip',
        filename='중기예보 조회서비스_오픈API활용가이드.zip',
        category_id=10,
        category_name='예특보',
        service_id=287,
        service_name='중기예보',
        kind='reference',
    ),
    ApiHubAttachment(
        title='BUFR decode 기술노트',
        url='/getAttachFile.do?fileName=GTS_DEC_BFR-decode.docx',
        filename='GTS_DEC_BFR-decode.docx',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        kind='reference',
    ),
    ApiHubAttachment(
        title='BUFR decode DB 테이블 명세서',
        url='/getAttachFile.do?fileName=GTS_DEC_BFR-table.xlsx',
        filename='GTS_DEC_BFR-table.xlsx',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        kind='data',
    ),
    ApiHubAttachment(
        title='BUFR Code Table',
        url='/getAttachFile.do?fileName=WMO306_vI2_BUFRCREX_CodeFlag_en.pdf',
        filename='WMO306_vI2_BUFRCREX_CodeFlag_en.pdf',
        category_id=12,
        category_name='세계기상',
        service_id=298,
        service_name='GTS 관측',
        kind='reference',
    ),
    ApiHubAttachment(
        title='GTS_(고층)국가_코드리스트',
        url='/getAttachFile.do?fileName=%EA%B8%B0%EC%83%81%EC%B2%AD43_%EC%84%B8%EA%B3%84%EA%B8%B0%EC%83%81%EC%A0%84%EB%AC%B8(GTS)_%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4_GTS_(%EA%B3%A0%EC%B8%B5)%EA%B5%AD%EA%B0%80_%EC%BD%94%EB%93%9C%EB%A6%AC%EC%8A%A4%ED%8A%B8.xlsx',
        filename='기상청43_세계기상전문(GTS)_조회서비스_GTS_(고층)국가_코드리스트.xlsx',
        category_id=12,
        category_name='세계기상',
        service_id=322,
        service_name='GTS 지점정보',
        kind='data',
    ),
    ApiHubAttachment(
        title='GTS_(지상)국가_코드리스트',
        url='/getAttachFile.do?fileName=%EA%B8%B0%EC%83%81%EC%B2%AD43_%EC%84%B8%EA%B3%84%EA%B8%B0%EC%83%81%EC%A0%84%EB%AC%B8(GTS)_%EC%A1%B0%ED%9A%8C%EC%84%9C%EB%B9%84%EC%8A%A4_GTS_(%EC%A7%80%EC%83%81)%EA%B5%AD%EA%B0%80_%EC%BD%94%EB%93%9C%EB%A6%AC%EC%8A%A4%ED%8A%B8.xlsx',
        filename='기상청43_세계기상전문(GTS)_조회서비스_GTS_(지상)국가_코드리스트.xlsx',
        category_id=12,
        category_name='세계기상',
        service_id=322,
        service_name='GTS 지점정보',
        kind='data',
    ),
    ApiHubAttachment(
        title='국가코드',
        url='/getAttachFile.do?fileName=country-list.txt',
        filename='country-list.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='자료 소개서',
        url='/getAttachFile.do?fileName=gsod-readme.txt',
        filename='gsod-readme.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='자료 설명서',
        url='/getAttachFile.do?fileName=gsod-readme.pdf',
        filename='gsod-readme.pdf',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='reference',
    ),
    ApiHubAttachment(
        title='자료 개선점',
        url='/getAttachFile.do?fileName=gsod-improvements.txt',
        filename='gsod-improvements.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='지점 정보',
        url='/getAttachFile.do?fileName=isd-history.txt',
        filename='isd-history.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='국가 코드',
        url='/getAttachFile.do?fileName=country-list.txt',
        filename='country-list.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='자료 소개서',
        url='/getAttachFile.do?fileName=GSOM_readme.txt',
        filename='GSOM_readme.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='자료 설명서',
        url='/getAttachFile.do?fileName=GSOM_documentation.pdf',
        filename='GSOM_documentation.pdf',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='reference',
    ),
    ApiHubAttachment(
        title='연/월 통합 상세 설명서',
        url='/getAttachFile.do?fileName=GSOM_GSOY_Description_Document_v1.0.2_20200219.pdf',
        filename='GSOM_GSOY_Description_Document_v1.0.2_20200219.pdf',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='reference',
    ),
    ApiHubAttachment(
        title='자료 소개서',
        url='/getAttachFile.do?fileName=GSOY_readme.txt',
        filename='GSOY_readme.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='자료 설명서',
        url='/getAttachFile.do?fileName=GSOY_documentation.pdf',
        filename='GSOY_documentation.pdf',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='reference',
    ),
    ApiHubAttachment(
        title='자료 소개서',
        url='/getAttachFile.do?fileName=14.igra2-readme.txt',
        filename='14.igra2-readme.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='지점 정보 목록',
        url='/getAttachFile.do?fileName=12.igra2-list-format.txt',
        filename='12.igra2-list-format.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='format',
    ),
    ApiHubAttachment(
        title='지점 정보',
        url='/getAttachFile.do?fileName=13.igra2-station-list.txt',
        filename='13.igra2-station-list.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='국가 코드',
        url='/getAttachFile.do?fileName=11.igra2-country-list.txt',
        filename='11.igra2-country-list.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='미국 주 코드',
        url='/getAttachFile.do?fileName=15.igra2-us-states.txt',
        filename='15.igra2-us-states.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='IGRA2 업그레이드 정보',
        url='/getAttachFile.do?fileName=16.status.txt',
        filename='16.status.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='자료 설명서',
        url='/getAttachFile.do?fileName=20.igra2-data-format.txt',
        filename='20.igra2-data-format.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='format',
    ),
    ApiHubAttachment(
        title='분석자료 설명서',
        url='/getAttachFile.do?fileName=30.igra2-derived-format.txt',
        filename='30.igra2-derived-format.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='format',
    ),
    ApiHubAttachment(
        title='메타정보 설명서',
        url='/getAttachFile.do?fileName=42.igra2-metadata-readme.txt',
        filename='42.igra2-metadata-readme.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='지점 메타정보',
        url='/getAttachFile.do?fileName=41.igra2-metadata.txt',
        filename='41.igra2-metadata.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='존데 정보 설명서',
        url='/getAttachFile.do?fileName=43.wmo-history-format.txt',
        filename='43.wmo-history-format.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='format',
    ),
    ApiHubAttachment(
        title='존데 정보',
        url='/getAttachFile.do?fileName=44.wmo-sonde-history.txt',
        filename='44.wmo-sonde-history.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='장비 정보',
        url='/getAttachFile.do?fileName=45.wmo-wndeq-history.txt',
        filename='45.wmo-wndeq-history.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='data',
    ),
    ApiHubAttachment(
        title='월평균 포멧',
        url='/getAttachFile.do?fileName=50.igra2-monthly-format.txt',
        filename='50.igra2-monthly-format.txt',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='format',
    ),
    ApiHubAttachment(
        title='자료 설명서',
        url='/getAttachFile.do?fileName=marinedoc.pdf',
        filename='marinedoc.pdf',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='reference',
    ),
    ApiHubAttachment(
        title='예제 파일',
        url='/getAttachFile.do?fileName=Marine_CSV_sample.csv',
        filename='Marine_CSV_sample.csv',
        category_id=12,
        category_name='세계기상',
        service_id=988,
        service_name='NCEI 관측·통계',
        kind='sample',
    ),
    ApiHubAttachment(
        title='저고도 중요기상예보 설명자료',
        url='/getAttachFile.do?fileName=(20240405)%EC%A0%80%EA%B3%A0%EB%8F%84%20%EC%A4%91%EC%9A%94%EA%B8%B0%EC%83%81%EC%98%88%EB%B3%B4%20%EC%84%A4%EB%AA%85%EC%9E%90%EB%A3%8C.pdf',
        filename='(20240405)저고도 중요기상예보 설명자료.pdf',
        category_id=14,
        category_name='항공기상',
        service_id=1043,
        service_name='저고도 기상지원',
        kind='reference',
    ),
    ApiHubAttachment(
        title='저고도 한반도 WINTEM 설명자료',
        url='/getAttachFile.do?fileName=(20240405)%EC%A0%80%EA%B3%A0%EB%8F%84%20%ED%95%9C%EB%B0%98%EB%8F%84%20WINTEM%20%EC%84%A4%EB%AA%85%EC%9E%90%EB%A3%8C.pdf',
        filename='(20240405)저고도 한반도 WINTEM 설명자료.pdf',
        category_id=14,
        category_name='항공기상',
        service_id=1043,
        service_name='저고도 기상지원',
        kind='reference',
    ),
    ApiHubAttachment(
        title='저고도 난류예측 설명자료(UM기반-gdum)',
        url='/getAttachFile.do?fileName=(20240405)%EC%A0%80%EA%B3%A0%EB%8F%84%20%EB%82%9C%EB%A5%98%EC%98%88%EC%B8%A1%20%EC%84%A4%EB%AA%85%EC%9E%90%EB%A3%8C.pdf',
        filename='(20240405)저고도 난류예측 설명자료.pdf',
        category_id=14,
        category_name='항공기상',
        service_id=1043,
        service_name='저고도 기상지원',
        kind='reference',
    ),
    ApiHubAttachment(
        title='저고도 난류예측 설명자료(KIM기반-kimg)',
        url='/getAttachFile.do?fileName=(20260401)%EC%A0%80%EA%B3%A0%EB%8F%84%EB%82%9C%EB%A5%98%EC%98%88%EC%B8%A1%EC%84%A4%EB%AA%85%EC%9E%90%EB%A3%8C.pdf',
        filename='(20260401)저고도난류예측설명자료.pdf',
        category_id=14,
        category_name='항공기상',
        service_id=1043,
        service_name='저고도 기상지원',
        kind='reference',
    ),
    ApiHubAttachment(
        title='LIDAR API 정의서',
        url='/getAttachFile.do?fileName=LIDAR.pdf',
        filename='LIDAR.pdf',
        category_id=14,
        category_name='항공기상',
        service_id=10655,
        service_name='LIDAR 관측자료',
        kind='reference',
    ),
)

APIHUB_ENDPOINTS_BY_NAME: dict[str, ApiHubEndpointSpec] = {
    endpoint.name: endpoint for endpoint in APIHUB_ENDPOINTS
}


class ApiHubGeneratedClient(ApiHubClient):
    """수집한 endpoint마다 하나의 편의 메서드를 제공하는 APIHub 클라이언트."""

    def endpoints(self) -> tuple[ApiHubEndpointSpec, ...]:
        return APIHUB_ENDPOINTS

    def endpoint(self, name: str) -> ApiHubEndpointSpec:
        return APIHUB_ENDPOINTS_BY_NAME[name]

    def sample_params(self, name: str) -> Mapping[str, str]:
        return self.endpoint(name).sample_params


    async def call_endpoint(
        self,
        name: str,
        params: Mapping[str, Any] | None = None,
        *,
        use_sample: bool = False,
    ) -> ApiHubResponse:
        spec = self.endpoint(name)
        request_params: dict[str, Any] = {}
        if use_sample:
            request_params.update(spec.sample_params)
        if params:
            request_params.update(params)
        if any(kind == "bare" for kind, _name in spec.query_parts):
            response = await self.request_query_parts(spec.path, spec.query_parts, request_params)
        else:
            response = await self.request_path(spec.path, request_params)
        if spec.response_kind == "structured":
            try:
                _check_apihub_result_code(response, endpoint=spec.path)
            except KmaError as exc:
                redact_exception(exc, self.auth_key, *credential_values(request_params))
                raise exc from None
        return response


    async def text_endpoint(
        self,
        name: str,
        params: Mapping[str, Any] | None = None,
        *,
        use_sample: bool = False,
        delimiter: str | None = None,
    ) -> ApiHubTextTable:
        response = await self.call_endpoint(name, params, use_sample=use_sample)
        return response.text_table(delimiter=delimiter)


    async def image_endpoint(
        self,
        name: str,
        params: Mapping[str, Any] | None = None,
        *,
        use_sample: bool = False,
    ) -> ApiHubImage:
        response = await self.call_endpoint(name, params, use_sample=use_sample)
        return response.image()

    async def kma_sfctm2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지상 관측자료 조회 / 1.1 시간자료

Path: /api/typ01/url/kma_sfctm2.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('kma_sfctm2', params, use_sample=use_sample))

    async def kma_sfctm3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지상 관측자료 조회 / 1.2 시간자료(기간 조회)

Path: /api/typ01/url/kma_sfctm3.php
파라미터: tm1, tm2,
stn, help"""
        return (await self.call_endpoint('kma_sfctm3', params, use_sample=use_sample))

    async def kma_sfcdd(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지상 관측자료 조회 / 1.3 일자료

Path: /api/typ01/url/kma_sfcdd.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('kma_sfcdd', params, use_sample=use_sample))

    async def kma_sfcdd3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지상 관측자료 조회 / 1.4 일자료(기간 조회)

Path: /api/typ01/url/kma_sfcdd3.php
파라미터: tm1, tm2, stn,
help"""
        return (await self.call_endpoint('kma_sfcdd3', params, use_sample=use_sample))

    async def kma_sfctm5(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지상 관측자료 조회 / 1.5 요소별 조회

Path: /api/typ01/url/kma_sfctm5.php
파라미터: tm2, obs, stn,
disp, help"""
        return (await self.call_endpoint('kma_sfctm5', params, use_sample=use_sample))

    async def sfc_norm1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 지상 평년값 조회

Path: /api/typ01/url/sfc_norm1.php
파라미터: norm, tmst, stn, MM1, DD1, MM2,
DD2"""
        return (await self.call_endpoint('sfc_norm1', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_year_sumry(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지상기상연보 조회 / 3.1 연요약자료조회

Path: /api/typ02/openApi/SfcYearlyInfoService/getYearSumry
파라미터: pageNo, numOfRows, dataType, year"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_year_sumry', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_year_sumry2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지상기상연보 조회 / 3.2 연요약자료(2)조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getYearSumry2
파라미터: pageNo, numOfRows, dataType,
year"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_year_sumry2', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_avg_ta_anamaly(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지상기상연보 조회 / 3.3 평균기온평년차조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getAvgTaAnamaly
파라미터: pageNo, numOfRows,
dataType, year"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_avg_ta_anamaly', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_rn_anamaly(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지상기상연보 조회 / 3.4 강수량평년차

Path: /api/typ02/openApi/SfcYearlyInfoService/getRnAnamaly
파라미터: pageNo, numOfRows, dataType, year"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_rn_anamaly', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_stn_phnmn_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지상기상연보 조회 / 3.5 지점별현상데이터조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getStnPhnmnData
파라미터: pageNo, numOfRows,
dataType, year, station"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_stn_phnmn_data', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_stn_phnmn_data2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지상기상연보 조회 / 3.6 지점별현상데이터(2)조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getStnPhnmnData2
파라미터: pageNo, numOfRows,
dataType, year, station"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_stn_phnmn_data2', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_stn_phnmn_data3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지상기상연보 조회 / 3.7 지점별현상데이터(3)조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getStnPhnmnData3
파라미터: pageNo, numOfRows,
dataType, year, station"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_stn_phnmn_data3', params, use_sample=use_sample))

    async def sfc_mtly_info_service_get_note(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 지상기상월보 조회 / 4.1 일러두기조회

Path: /api/typ02/openApi/SfcMtlyInfoService/getNote
파라미터:
pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('sfc_mtly_info_service_get_note', params, use_sample=use_sample))

    async def sfc_mtly_info_service_get_sfc_stn_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 지상기상월보 조회 / 4.2 지상관측지점일람표조회

Path:
/api/typ02/openApi/SfcMtlyInfoService/getSfcStnLstTbl
파라미터: pageNo, numOfRows, dataType,
year, month"""
        return (await self.call_endpoint('sfc_mtly_info_service_get_sfc_stn_lst_tbl', params, use_sample=use_sample))

    async def sfc_mtly_info_service_get_mm_sumry(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 지상기상월보 조회 / 4.3 월요약자료조회

Path: /api/typ02/openApi/SfcMtlyInfoService/getMmSumry
파라미터:
pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('sfc_mtly_info_service_get_mm_sumry', params, use_sample=use_sample))

    async def sfc_mtly_info_service_get_mm_sumry2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 지상기상월보 조회 / 4.4 월요약자료(2)조회

Path: /api/typ02/openApi/SfcMtlyInfoService/getMmSumry2
파라미터: pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('sfc_mtly_info_service_get_mm_sumry2', params, use_sample=use_sample))

    async def sfc_mtly_info_service_get_daily_wthr_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 지상기상월보 조회 / 4.5 해당월의일별기상자료조회

Path:
/api/typ02/openApi/SfcMtlyInfoService/getDailyWthrData
파라미터: pageNo, numOfRows,
dataType, year, month, station"""
        return (await self.call_endpoint('sfc_mtly_info_service_get_daily_wthr_data', params, use_sample=use_sample))

    async def alw_sfc_sfc_ww_pnt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. (그래픽) 지상기상현상(관서) 조회 / 5.1 현상(관서)

Path: /api/typ03/php/alw/sfc/sfc_ww_pnt.php
파라미터:
obs, tm, val, stn, obj, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov"""
        return (await self.call_endpoint('alw_sfc_sfc_ww_pnt', params, use_sample=use_sample))

    async def aws2_min(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.1 AWS 매분자료

Path: /api/typ01/cgi-bin/url/nph-aws2_min
파라미터: tm2, stn,
disp, help"""
        return (await self.call_endpoint('aws2_min', params, use_sample=use_sample))

    async def aws2_min_lst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.2 AWS 초상온도

Path: /api/typ01/cgi-bin/url/nph-aws2_min_lst
파라미터: tm2,
stn, disp, help"""
        return (await self.call_endpoint('aws2_min_lst', params, use_sample=use_sample))

    async def aws2_min_cloud(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.3 AWS 운고 운량

Path: /api/typ01/cgi-bin/url/nph-aws2_min_cloud
파라미터:
tm2, stn, disp, help"""
        return (await self.call_endpoint('aws2_min_cloud', params, use_sample=use_sample))

    async def aws2_min_ca2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.4 AWS 운고 운량(특정기간 평균 값)

Path: /api/typ01/cgi-bin/url/nph-aws2_min_ca2
파라미터: tm2, itv, range, stn, disp, help"""
        return (await self.call_endpoint('aws2_min_ca2', params, use_sample=use_sample))

    async def aws2_min_ca3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.5 AWS 운고 운량(특정기간 최소/최고 값)

Path: /api/typ01/cgi-bin/url/nph-
aws2_min_ca3
파라미터: tm2, itv, range, stn, disp, help"""
        return (await self.call_endpoint('aws2_min_ca3', params, use_sample=use_sample))

    async def aws2_min_vis(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.6 AWS2 시정자료

Path: /api/typ01/cgi-bin/url/nph-aws2_min_vis
파라미터: tm2,
stn, disp, help"""
        return (await self.call_endpoint('aws2_min_vis', params, use_sample=use_sample))

    async def aws2_min_vis3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.7 AWS2 시정자료(평균·최소·최고 시정)

Path: /api/typ01/cgi-bin/url/nph-
aws2_min_vis3
파라미터: tm2, itv, range, stn, disp, help"""
        return (await self.call_endpoint('aws2_min_vis3', params, use_sample=use_sample))

    async def aws2_min_ww1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.8 AWS2 현천자료

Path: /api/typ01/cgi-bin/url/nph-aws2_min_ww1
파라미터: tm2,
itv, range, stn, help"""
        return (await self.call_endpoint('aws2_min_ww1', params, use_sample=use_sample))

    async def aws2_min_ww2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 매분자료 조회 / 1.9 AWS2 현천, 분석

Path: /api/typ01/cgi-bin/url/nph-aws2_min_ww2
파라미터:
tm2, itv, range, stn, disp, help"""
        return (await self.call_endpoint('aws2_min_ww2', params, use_sample=use_sample))

    async def aws3_min_mob(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 이동형 관측자료 조회 / 2.1 이동형 관측자료

Path: /api/typ01/cgi-bin/url/nph-aws3_min_mob
파라미터: tm1,
tm2, stn, disp, help"""
        return (await self.call_endpoint('aws3_min_mob', params, use_sample=use_sample))

    async def awsh(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. AWS 시간통계 자료 조회 / 3.1.1 기온

Path: /api/typ01/url/awsh.php
파라미터: var, tm, help"""
        return (await self.call_endpoint('awsh', params, use_sample=use_sample))

    async def awsh_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. AWS 시간통계 자료 조회 / 3.1.6 정시자료

Path: /api/typ01/url/awsh.php
파라미터: tm, help"""
        return (await self.call_endpoint('awsh_2', params, use_sample=use_sample))

    async def sfc_aws_day(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 지상 및 AWS 일통계 자료 조회 / 4.1 요소별 조회

Path: /api/typ01/url/sfc_aws_day.php
파라미터: tm2, obs,
stn, disp, help"""
        return (await self.call_endpoint('sfc_aws_day', params, use_sample=use_sample))

    async def aws_yearly_info_service_get_stnby_mm_sumry(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 방재기상연보 조회 / 5.1 지점별월요약자료조회

Path:
/api/typ02/openApi/AwsYearlyInfoService/getStnbyMmSumry
파라미터: pageNo, numOfRows,
dataType, year, month, station"""
        return (await self.call_endpoint('aws_yearly_info_service_get_stnby_mm_sumry', params, use_sample=use_sample))

    async def aws_yearly_info_service_get_year_sumry(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 방재기상연보 조회 / 5.2 연요약자료조회

Path: /api/typ02/openApi/AwsYearlyInfoService/getYearSumry
파라미터: pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('aws_yearly_info_service_get_year_sumry', params, use_sample=use_sample))

    async def aws_yearly_info_service_get_aws_stn_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 방재기상연보 조회 / 5.3 방재기상관측지점일람표조회

Path:
/api/typ02/openApi/AwsYearlyInfoService/getAwsStnLstTbl
파라미터: pageNo, numOfRows,
dataType, year, month"""
        return (await self.call_endpoint('aws_yearly_info_service_get_aws_stn_lst_tbl', params, use_sample=use_sample))

    async def aws_yearly_info_service_get_note(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 방재기상연보 조회 / 5.4 일러두기조회

Path: /api/typ02/openApi/AwsYearlyInfoService/getNote
파라미터:
pageNo, numOfRows, dataType, year"""
        return (await self.call_endpoint('aws_yearly_info_service_get_note', params, use_sample=use_sample))

    async def aws_mtly_info_service_get_daily_aws_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 방재기상월보 조회 / 6.1 일별방재기상관측자료조회

Path:
/api/typ02/openApi/AwsMtlyInfoService/getDailyAwsData
파라미터: pageNo, numOfRows, dataType,
year, month, station"""
        return (await self.call_endpoint('aws_mtly_info_service_get_daily_aws_data', params, use_sample=use_sample))

    async def aws_mtly_info_service_get_mm_sumry(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 방재기상월보 조회 / 6.2 월요약자료조회

Path: /api/typ02/openApi/AwsMtlyInfoService/getMmSumry
파라미터:
pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('aws_mtly_info_service_get_mm_sumry', params, use_sample=use_sample))

    async def aws_mtly_info_service_get_aws_stn_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 방재기상월보 조회 / 6.3 방재기상관측지점일람표조회

Path:
/api/typ02/openApi/AwsMtlyInfoService/getAwsStnLstTbl
파라미터: pageNo, numOfRows, dataType,
year, month"""
        return (await self.call_endpoint('aws_mtly_info_service_get_aws_stn_lst_tbl', params, use_sample=use_sample))

    async def aws_mtly_info_service_get_note(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 방재기상월보 조회 / 6.4 일러두기조회

Path: /api/typ02/openApi/AwsMtlyInfoService/getNote
파라미터:
pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('aws_mtly_info_service_get_note', params, use_sample=use_sample))

    async def alw_aws_aws_ww_pnt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. (그래픽) 지상기상현상(관서) 조회 / 7.1 현상(현천계)

Path: /api/typ03/php/alw/aws/aws_ww_pnt.php
파라미터:
obs, tm, val, stn, obj, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov"""
        return (await self.call_endpoint('alw_aws_aws_ww_pnt', params, use_sample=use_sample))

    async def aws3_nph_aws_day_img1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. (그래픽) 일기상통계 조회

Path: /api/typ03/cgi/aws3/nph-aws_day_img1
파라미터: obs, tm, val, stn,
obj, map, grid, legend, size, zoom_level, zoom_x, zoom_y"""
        return (await self.call_endpoint('aws3_nph_aws_day_img1', params, use_sample=use_sample))

    async def aws3_nph_aws_min_img1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. (그래픽) AWS 분포도 조회

Path: /api/typ03/cgi/aws3/nph-aws_min_img1
파라미터: obs, tm, val, stn,
obj, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov, _DT"""
        return (await self.call_endpoint('aws3_nph_aws_min_img1', params, use_sample=use_sample))

    async def aws3_nph_aws_min_img2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. (그래픽) AWS 분포도 조회

Path: /api/typ03/cgi/aws3/nph-aws_min_img2
파라미터: obs, tm, val, stn,
obj, ws_ms, map, grid, legend"""
        return (await self.call_endpoint('aws3_nph_aws_min_img2', params, use_sample=use_sample))

    async def alw_aws_aws_obs_pnt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. (그래픽) AWS 분포도 조회

Path: /api/typ03/php/alw/aws/aws_obs_pnt.php
파라미터: obs, tm, val,
stn, obj, map, grid, legend, size, itv"""
        return (await self.call_endpoint('alw_aws_aws_obs_pnt', params, use_sample=use_sample))

    async def alw_sea_sea_obs_pnt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. (그래픽) AWS 분포도 조회

Path: /api/typ03/php/alw/sea/sea_obs_pnt.php
파라미터: obs, tm, val,
stn, obj, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov, _DT"""
        return (await self.call_endpoint('alw_sea_sea_obs_pnt', params, use_sample=use_sample))

    async def aws3_nph_awsm_tms_h06(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. (그래픽) AWS 시계열 조회 / 10.1 6시간

Path: /api/typ03/cgi/aws3/nph-awsm_tms_h06
파라미터: arg1,
arg2, arg3, arg4, arg5, arg6, _DT"""
        return (await self.call_endpoint('aws3_nph_awsm_tms_h06', params, use_sample=use_sample))

    async def aws3_nph_awsm_tms_h12(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. (그래픽) AWS 시계열 조회 / 10.2 12시간

Path: /api/typ03/cgi/aws3/nph-awsm_tms_h12
파라미터: arg1,
arg2, arg3, arg4, arg5, arg6, arg7, _DT"""
        return (await self.call_endpoint('aws3_nph_awsm_tms_h12', params, use_sample=use_sample))

    async def aws2_nph_awsm_tms_h24(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. (그래픽) AWS 시계열 조회 / 10.3 24시간

Path: /api/typ03/cgi/aws2/nph-awsm_tms_h24
파라미터: arg1,
arg2, arg3, arg4, arg5, arg6"""
        return (await self.call_endpoint('aws2_nph_awsm_tms_h24', params, use_sample=use_sample))

    async def aws2_nph_awsm_tms_d02(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. (그래픽) AWS 시계열 조회 / 10.4 2일

Path: /api/typ03/cgi/aws2/nph-awsm_tms_d02
파라미터: arg1,
arg2, arg3, arg4, arg5, arg6, arg7"""
        return (await self.call_endpoint('aws2_nph_awsm_tms_d02', params, use_sample=use_sample))

    async def aws2_nph_awsm_tms_d04(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. (그래픽) AWS 시계열 조회 / 10.5 4일

Path: /api/typ03/cgi/aws2/nph-awsm_tms_d04
파라미터: arg1,
arg2, arg3, arg4, arg5, arg6"""
        return (await self.call_endpoint('aws2_nph_awsm_tms_d04', params, use_sample=use_sample))

    async def aws2_nph_awsm_tms_d08(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. (그래픽) AWS 시계열 조회 / 10.6 8일

Path: /api/typ03/cgi/aws2/nph-awsm_tms_d08
파라미터: arg1,
arg2, arg3, arg4, arg5, arg6"""
        return (await self.call_endpoint('aws2_nph_awsm_tms_d08', params, use_sample=use_sample))

    async def aws2_nph_awsm_tms_d12(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. (그래픽) AWS 시계열 조회 / 10.7 12일

Path: /api/typ03/cgi/aws2/nph-awsm_tms_d12
파라미터: arg1,
arg2, arg3, arg4, arg5, arg6"""
        return (await self.call_endpoint('aws2_nph_awsm_tms_d12', params, use_sample=use_sample))

    async def aws3_nph_aws_day_imgp1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. (그래픽) AWS 분포도 조회(배경지도 없음) / 11.1 일 최고기온

Path: /api/typ03/cgi/aws3/nph-aws_day_imgp1
파라미터: PROJ, map, grid, itv, dataDtlCd, obs, stn, size, STARTX, STARTY, ENDX, ENDY,
ZOOMLVL, selWs, tm, tm_st, tm_ed, tm2"""
        return (await self.call_endpoint('aws3_nph_aws_day_imgp1', params, use_sample=use_sample))

    async def aws3_nph_aws_min_imgp1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. (그래픽) AWS 분포도 조회(배경지도 없음) / 11.2 강우감지

Path: /api/typ03/cgi/aws3/nph-aws_min_imgp1
파라미터: PROJ, map, grid, itv, dataDtlCd, obs, stn, size, STARTX, STARTY, ENDX, ENDY,
ZOOMLVL, selWs, tm, tm_st, tm_ed, tm2"""
        return (await self.call_endpoint('aws3_nph_aws_min_imgp1', params, use_sample=use_sample))

    async def aws3_nph_aws_min_imgp2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. (그래픽) AWS 분포도 조회(배경지도 없음) / 11.3 바람벡터

Path: /api/typ03/cgi/aws3/nph-aws_min_imgp2
파라미터: PROJ, map, grid, itv, dataDtlCd, obs, stn, size, STARTX, STARTY, ENDX, ENDY,
ZOOMLVL, selWs, tm, tm_st, tm_ed, tm2"""
        return (await self.call_endpoint('aws3_nph_aws_min_imgp2', params, use_sample=use_sample))

    async def sts_ta(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 기온 기후통계데이터 조회 / 1.1.1 기온 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_ta.php
파라미터:
tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_ta', params, use_sample=use_sample))

    async def sts_ta_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 기온 기후통계데이터 조회 / 1.1.4 기온 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_ta.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_ta_2', params, use_sample=use_sample))

    async def sts_si(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 일사 기후통계데이터 조회 / 2.1.1 일사 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_si.php
파라미터:
tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_si', params, use_sample=use_sample))

    async def sts_si_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 일사 기후통계데이터 조회 / 2.1.4 일사 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_si.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_si_2', params, use_sample=use_sample))

    async def sts_ss(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 일조 기후통계데이터 조회 / 3.1.1 일조 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_ss.php
파라미터:
tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_ss', params, use_sample=use_sample))

    async def sts_ss_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 일조 기후통계데이터 조회 / 3.1.4 일조 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_ss.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_ss_2', params, use_sample=use_sample))

    async def sts_pa(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 기압 기후통계데이터 조회 / 4.1.1 기압 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_pa.php
파라미터:
tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_pa', params, use_sample=use_sample))

    async def sts_pa_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 기압 기후통계데이터 조회 / 4.1.4 기압 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_pa.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_pa_2', params, use_sample=use_sample))

    async def sts_wind(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 바람 기후통계데이터 조회 / 5.1.1 바람 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_wind.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_wind', params, use_sample=use_sample))

    async def sts_wind_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 바람 기후통계데이터 조회 / 5.1.4 바람 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_wind.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_wind_2', params, use_sample=use_sample))

    async def sts_td(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 이슬점온도 기후통계데이터 조회 / 6.1.1 이슬점온도 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_td.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_td', params, use_sample=use_sample))

    async def sts_td_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 이슬점온도 기후통계데이터 조회 / 6.1.4 이슬점온도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_td.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_td_2', params, use_sample=use_sample))

    async def sts_ts(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 지면온도 기후통계데이터 조회 / 7.1.1 지면온도 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_ts.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_ts', params, use_sample=use_sample))

    async def sts_ts_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 지면온도 기후통계데이터 조회 / 7.1.4 지면온도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_ts.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_ts_2', params, use_sample=use_sample))

    async def sts_tg(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 초상온도 기후통계데이터 조회 / 8.1.1 초상온도 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_tg.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_tg', params, use_sample=use_sample))

    async def sts_tg_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 초상온도 기후통계데이터 조회 / 8.1.4 초상온도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_tg.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_tg_2', params, use_sample=use_sample))

    async def sts_te(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 지중온도 기후통계데이터 조회 / 9.1.1 지중온도 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_te.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_te', params, use_sample=use_sample))

    async def sts_te_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 지중온도 기후통계데이터 조회 / 9.1.4 지중온도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_te.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_te_2', params, use_sample=use_sample))

    async def sts_rhm(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. 습도 기후통계데이터 조회 / 10.1.1 습도 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_rhm.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_rhm', params, use_sample=use_sample))

    async def sts_rhm_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. 습도 기후통계데이터 조회 / 10.1.4 습도 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_rhm.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_rhm_2', params, use_sample=use_sample))

    async def sts_pv(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. 증기압 기후통계데이터 조회 / 11.1.1 증기압 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_pv.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_pv', params, use_sample=use_sample))

    async def sts_pv_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. 증기압 기후통계데이터 조회 / 11.1.4 증기압 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_pv.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_pv_2', params, use_sample=use_sample))

    async def sts_cloud(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """12. 구름 기후통계데이터 조회 / 12.1.1 구름 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_cloud.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_cloud', params, use_sample=use_sample))

    async def sts_cloud_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """12. 구름 기후통계데이터 조회 / 12.1.4 구름 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_cloud.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_cloud_2', params, use_sample=use_sample))

    async def sts_vs(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """13. 시정 기후통계데이터 조회 / 13.1.1 시정 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_vs.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_vs', params, use_sample=use_sample))

    async def sts_vs_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """13. 시정 기후통계데이터 조회 / 13.1.4 시정 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_vs.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_vs_2', params, use_sample=use_sample))

    async def sts_rn(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """14. 강수량 기후통계데이터 조회 / 14.1.1 강수량 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_rn.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_rn', params, use_sample=use_sample))

    async def sts_rn_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """14. 강수량 기후통계데이터 조회 / 14.1.4 강수량 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_rn.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_rn_2', params, use_sample=use_sample))

    async def sts_sd(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """15. 적설 기후통계데이터 조회 / 15.1.1 적설 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_sd.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_sd', params, use_sample=use_sample))

    async def sts_sd_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """15. 적설 기후통계데이터 조회 / 15.1.4 적설 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_sd.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_sd_2', params, use_sample=use_sample))

    async def sts_ev(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """16. 증발량 기후통계데이터 조회 / 16.1.1 증발량 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_ev.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_ev', params, use_sample=use_sample))

    async def sts_ev_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """16. 증발량 기후통계데이터 조회 / 16.1.4 증발량 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_ev.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_ev_2', params, use_sample=use_sample))

    async def sts_ydst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """17. 황사 기후통계데이터 조회 / 17.1.1 황사 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_ydst.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_ydst', params, use_sample=use_sample))

    async def sts_ydst_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """17. 황사 기후통계데이터 조회 / 17.1.4 황사 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_ydst.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_ydst_2', params, use_sample=use_sample))

    async def sts_fog(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """18. 안개 기후통계데이터 조회 / 18.1.1 안개 기후통계 데이터 일자료 조회(전체지점)

Path: /api/typ01/url/sts_fog.php
파라미터: tm1, tm2, stn_id, help, disp"""
        return (await self.call_endpoint('sts_fog', params, use_sample=use_sample))

    async def sts_fog_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """18. 안개 기후통계데이터 조회 / 18.1.4 안개 기후통계 데이터 일자료 조회(임의의 위경도와 가까운 3개 지점)

Path:
/api/typ01/url/sts_fog.php
파라미터: tm1, tm2, lat, lon, help, disp"""
        return (await self.call_endpoint('sts_fog_2', params, use_sample=use_sample))

    async def nko_sfctm(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 북한 지상 자료 조회 / 1.1 북한 지상관측

Path: /api/typ01/url/nko_sfctm.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('nko_sfctm', params, use_sample=use_sample))

    async def sfc_nko_norm1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 북한 지상 평년값 조회

Path: /api/typ01/url/sfc_nko_norm1.php
파라미터: norm, tmst, stn, MM1, DD1,
MM2, DD2"""
        return (await self.call_endpoint('sfc_nko_norm1', params, use_sample=use_sample))

    async def kma_pm10(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 기상청 PM10 관측자료 조회

Path: /api/typ01/url/kma_pm10.php
파라미터: tm1, tm2"""
        return (await self.call_endpoint('kma_pm10', params, use_sample=use_sample))

    async def stn_pm10_inf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 황사관측자료 조회 / 2.1 황사지점정보

Path: /api/typ01/url/stn_pm10_inf.php
파라미터: inf, stn, tm,
help"""
        return (await self.call_endpoint('stn_pm10_inf', params, use_sample=use_sample))

    async def dst_pm10_tm(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 황사관측자료 조회 / 2.2 황사(PM10) 관측자료

Path: /api/typ01/url/dst_pm10_tm.php
파라미터: tm, org,
stn, data, mode, help"""
        return (await self.call_endpoint('dst_pm10_tm', params, use_sample=use_sample))

    async def dst_pm10_tm_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 황사관측자료 조회 / 2.2 황사(PM10) 관측자료

Path: /api/typ01/url/dst_pm10_tm.php
파라미터: tm, org"""
        return (await self.call_endpoint('dst_pm10_tm_2', params, use_sample=use_sample))

    async def dst_pm10_hr(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 황사관측자료 조회 / 2.3 황사(PM10) 시간통계자료

Path: /api/typ01/url/dst_pm10_hr.php
파라미터: tm, org,
stn, mode, help"""
        return (await self.call_endpoint('dst_pm10_hr', params, use_sample=use_sample))

    async def dst_pm10_hr_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 황사관측자료 조회 / 2.3 황사(PM10) 시간통계자료

Path: /api/typ01/url/dst_pm10_hr.php
파라미터: tm, org"""
        return (await self.call_endpoint('dst_pm10_hr_2', params, use_sample=use_sample))

    async def ydst_info_service_get_ydst_satlit_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 황사정보(위성영상, 일기도, 관측자료) 조회서비스 / 3.1 황사위성영상조회

Path:
/api/typ02/openApi/YdstInfoService/getYdstSatlitImg
파라미터: pageNo, numOfRows, dataType,
time"""
        return (await self.call_endpoint('ydst_info_service_get_ydst_satlit_img', params, use_sample=use_sample))

    async def ydst_info_service_get_ydst_obs(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 황사정보(위성영상, 일기도, 관측자료) 조회서비스 / 3.2 황사관측조회

Path:
/api/typ02/openApi/YdstInfoService/getYdstObs
파라미터: pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('ydst_info_service_get_ydst_obs', params, use_sample=use_sample))

    async def ydst_info_service_get_ydst_sfc_chart(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 황사정보(위성영상, 일기도, 관측자료) 조회서비스 / 3.3 황사일기도조회

Path:
/api/typ02/openApi/YdstInfoService/getYdstSfcChart
파라미터: pageNo, numOfRows, dataType,
time"""
        return (await self.call_endpoint('ydst_info_service_get_ydst_sfc_chart', params, use_sample=use_sample))

    async def stn_snow(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 적설관측자료 조회 / 1.1 적설관측지점

Path: /api/typ01/url/stn_snow.php
파라미터: stn, tm, mode, help"""
        return (await self.call_endpoint('stn_snow', params, use_sample=use_sample))

    async def kma_snow1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 적설관측자료 조회 / 1.2.1 적설

Path: /api/typ01/url/kma_snow1.php
파라미터: sd, tm, help"""
        return (await self.call_endpoint('kma_snow1', params, use_sample=use_sample))

    async def kma_snow2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 적설관측자료 조회 / 1.3 기간

Path: /api/typ01/url/kma_snow2.php
파라미터: tm, tm_st, snow, help"""
        return (await self.call_endpoint('kma_snow2', params, use_sample=use_sample))

    async def kma_snow_day(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 적설관측자료 조회 / 1.4.1 최심적설,최심신적설

Path: /api/typ01/url/kma_snow_day.php
파라미터: sd, tm,
tm_st, stn, snow, help"""
        return (await self.call_endpoint('kma_snow_day', params, use_sample=use_sample))

    async def kma_snow_day_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 적설관측자료 조회 / 1.4.2 최심적설

Path: /api/typ01/url/kma_snow_day.php
파라미터: sd, tm, tm_st,
help"""
        return (await self.call_endpoint('kma_snow_day_2', params, use_sample=use_sample))

    async def kma_sfctm_uv(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 자외선관측자료 조회

Path: /api/typ01/url/kma_sfctm_uv.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('kma_sfctm_uv', params, use_sample=use_sample))

    async def aws_nph_aws_min_obj(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. AWS 객관분석 격자자료 조회

Path: /api/typ01/cgi-bin/aws/nph-aws_min_obj
파라미터: obs, tm, obj,
map, grid, stn, gov"""
        return (await self.call_endpoint('aws_nph_aws_min_obj', params, use_sample=use_sample))

    async def aws_nph_sfc_obs_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. AWS 객관분석 분포도 조회

Path: /api/typ01/cgi-bin/aws/nph-sfc_obs_img
파라미터: tm, obs, acc,
val, stn, obj, map, xp, yp, lon, lat, zoom, size, legend, lonlat, typ, wv, gov"""
        return (await self.call_endpoint('aws_nph_sfc_obs_img', params, use_sample=use_sample))

    async def sfc_ssn(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 계절관측 자료 조회 / 1.1.1 단일지점 전요소 기간조회

Path: /api/typ01/url/sfc_ssn.php
파라미터: stn, tm1,
tm2"""
        return (await self.call_endpoint('sfc_ssn', params, use_sample=use_sample))

    async def sfc_ssn_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 계절관측 자료 조회 / 1.1.2 전지점 단일요소 기간조회

Path: /api/typ01/url/sfc_ssn.php
파라미터: stn, tm1,
tm2, ssn"""
        return (await self.call_endpoint('sfc_ssn_2', params, use_sample=use_sample))

    async def sfc_ssn_norm(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 계절관측 평년자료 조회 / 2.1.1 전지점 전요소 조회

Path: /api/typ01/url/sfc_ssn_norm.php
파라미터: tmst,
stn, MM1, DD1, MM2, DD2"""
        return (await self.call_endpoint('sfc_ssn_norm', params, use_sample=use_sample))

    async def sfc_ssn_norm_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 계절관측 평년자료 조회 / 2.1.2 전지점 단일요소 조회

Path: /api/typ01/url/sfc_ssn_norm.php
파라미터: stn,
MM1, DD1, MM2, DD2, ssn"""
        return (await self.call_endpoint('sfc_ssn_norm_2', params, use_sample=use_sample))

    async def stn_inf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지상관측 지점정보 조회 / 1.1.1 지상

Path: /api/typ01/url/stn_inf.php
파라미터: inf, stn, tm, help"""
        return (await self.call_endpoint('stn_inf', params, use_sample=use_sample))

    async def sea_obs(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 해양 종합 관측자료 조회 / 1.1 해양기상종합관측(해양기상부이·파고부이·표류부이 등)

Path: /api/typ01/url/sea_obs.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('sea_obs', params, use_sample=use_sample))

    async def kma_buoy2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 해양 종합 관측자료 조회 / 1.2 해양기상부이(기간조회)

Path: /api/typ01/url/kma_buoy2.php
파라미터: tm1, tm2,
stn, help"""
        return (await self.call_endpoint('kma_buoy2', params, use_sample=use_sample))

    async def kma_buoy(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 기상청 부이자료 조회 / 2.1 해양기상부이

Path: /api/typ01/url/kma_buoy.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('kma_buoy', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_note(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.1 일러두기조회

Path: /api/typ02/openApi/SeaMtlyInfoService/getNote
파라미터:
pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_note', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_buoy_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.2 지점일람표(부이)조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getBuoyLstTbl
파라미터: pageNo, numOfRows, dataType,
year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_buoy_lst_tbl', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_lhaws_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.3 지점일람표(등표)조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getLhawsLstTbl
파라미터: pageNo, numOfRows, dataType,
year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_lhaws_lst_tbl', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_wave_buoy_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.4 지점일람표(파고부이)조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getWaveBuoyLstTbl
파라미터: pageNo, numOfRows,
dataType, year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_wave_buoy_lst_tbl', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_obs_open_year(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.5 관측개시연도조회

Path: /api/typ02/openApi/SeaMtlyInfoService/getObsOpenYear
파라미터: pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_obs_open_year', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_buoy_mm_sumry(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.6 해양기상부이월요약자료조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getBuoyMmSumry
파라미터: pageNo, numOfRows, dataType,
year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_buoy_mm_sumry', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_buoy_mm_sumry2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.7 해양기상부이월요약자료(2)조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getBuoyMmSumry2
파라미터: pageNo, numOfRows, dataType,
year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_buoy_mm_sumry2', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_daily_buoy(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.8 일별(부이)기상자료조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getDailyBuoy
파라미터: pageNo, numOfRows, dataType,
year, month, station"""
        return (await self.call_endpoint('sea_mtly_info_service_get_daily_buoy', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_lhaws_mm_sumry(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.9 등표기상관측장비월요약자료조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getLhawsMmSumry
파라미터: pageNo, numOfRows, dataType,
year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_lhaws_mm_sumry', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_lhaws_mm_sumry2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.10 등표기상관측장비월요약자료(2)조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getLhawsMmSumry2
파라미터: pageNo, numOfRows,
dataType, year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_lhaws_mm_sumry2', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_daily_lhaws(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.11 일별(등표)기상자료조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getDailyLhaws
파라미터: pageNo, numOfRows, dataType,
year, month, station"""
        return (await self.call_endpoint('sea_mtly_info_service_get_daily_lhaws', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_wave_buoy_mm_sumry(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.12 파고부이월요약자료조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getWaveBuoyMmSumry
파라미터: pageNo, numOfRows,
dataType, year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_wave_buoy_mm_sumry', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_wave_buoy_mm_sumry2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.13 파고부이월요약자료(2)조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getWaveBuoyMmSumry2
파라미터: pageNo, numOfRows,
dataType, year, month"""
        return (await self.call_endpoint('sea_mtly_info_service_get_wave_buoy_mm_sumry2', params, use_sample=use_sample))

    async def sea_mtly_info_service_get_daily_wave_buoy(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 해양기상월보 조회 / 3.14 일별(파고부이)기상자료조회

Path:
/api/typ02/openApi/SeaMtlyInfoService/getDailyWaveBuoy
파라미터: pageNo, numOfRows,
dataType, year, month, station"""
        return (await self.call_endpoint('sea_mtly_info_service_get_daily_wave_buoy', params, use_sample=use_sample))

    async def aws3_nph_sea_obs_imgp1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 해양관측 공간분포 조회(배경지도 없음) / 4.1 해양:파고

Path: /api/typ03/cgi/aws3/nph-sea_obs_imgp1
파라미터: 없음"""
        return (await self.call_endpoint('aws3_nph_sea_obs_imgp1', params, use_sample=use_sample))

    async def kma_lhaws(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 기상청 등표자료 조회

Path: /api/typ01/url/kma_lhaws.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('kma_lhaws', params, use_sample=use_sample))

    async def kma_lhaws2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 기상청 등표자료 조회

Path: /api/typ01/url/kma_lhaws2.php
파라미터: tm1, tm2, stn, help"""
        return (await self.call_endpoint('kma_lhaws2', params, use_sample=use_sample))

    async def kma_kship(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 기상청 기상1호/기상2000호 자료

Path: /api/typ01/url/kma_kship.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('kma_kship', params, use_sample=use_sample))

    async def upp_temp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 국내 고층(TEMP) 자료 조회 / 1.1 레윈존데관측

Path: /api/typ01/url/upp_temp.php
파라미터: tm, stn, pa,
help"""
        return (await self.call_endpoint('upp_temp', params, use_sample=use_sample))

    async def sea_kship_temp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 국내 고층(TEMP) 자료 조회 / 1.2 기상1호(레윈존데)

Path: /api/typ01/url/sea_kship_temp.php
파라미터: tm,
stn, pa, help"""
        return (await self.call_endpoint('sea_kship_temp', params, use_sample=use_sample))

    async def upp_mbl_temp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 국내 고층(TEMP) 자료 조회 / 1.3 이동기상관측(레윈존데)

Path: /api/typ01/url/upp_mbl_temp.php
파라미터: tm,
stn, pa, help"""
        return (await self.call_endpoint('upp_mbl_temp', params, use_sample=use_sample))

    async def upp_raw_max(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 국내 레윈존데 최대고도 자료 조회

Path: /api/typ01/url/upp_raw_max.php
파라미터: tm1, tm2, stn, help"""
        return (await self.call_endpoint('upp_raw_max', params, use_sample=use_sample))

    async def upp_idx(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 국내 레윈존데 분석자료(안정도 등) 조회

Path: /api/typ01/url/upp_idx.php
파라미터: tm1, tm2, stn, help"""
        return (await self.call_endpoint('upp_idx', params, use_sample=use_sample))

    async def upp_mtly_info_service_get_note(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 고층기상월보 조회 / 4.1 일러두기조회

Path: /api/typ02/openApi/UppMtlyInfoService/getNote
파라미터:
pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('upp_mtly_info_service_get_note', params, use_sample=use_sample))

    async def upp_mtly_info_service_get_upp_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 고층기상월보 조회 / 4.2 고층관측지점일람표조회

Path: /api/typ02/openApi/UppMtlyInfoService/getUppLstTbl
파라미터: pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('upp_mtly_info_service_get_upp_lst_tbl', params, use_sample=use_sample))

    async def upp_mtly_info_service_get_std_isbrsf_value(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 고층기상월보 조회 / 4.3 표준등압면별일/월값조회

Path:
/api/typ02/openApi/UppMtlyInfoService/getStdIsbrsfValue
파라미터: pageNo, numOfRows,
dataType, year, month, station"""
        return (await self.call_endpoint('upp_mtly_info_service_get_std_isbrsf_value', params, use_sample=use_sample))

    async def upp_mtly_info_service_get_max_wind(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 고층기상월보 조회 / 4.4 권계면과최대풍조회

Path: /api/typ02/openApi/UppMtlyInfoService/getMaxWind
파라미터: pageNo, numOfRows, dataType, year, month"""
        return (await self.call_endpoint('upp_mtly_info_service_get_max_wind', params, use_sample=use_sample))

    async def upp_mtly_info_service_get_ta_hm_level(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 고층기상월보 조회 / 4.5 기온과습도의유의고도조회

Path:
/api/typ02/openApi/UppMtlyInfoService/getTaHmLevel
파라미터: pageNo, numOfRows, dataType,
year, month, station"""
        return (await self.call_endpoint('upp_mtly_info_service_get_ta_hm_level', params, use_sample=use_sample))

    async def upp_mtly_info_service_get_wind_level(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 고층기상월보 조회 / 4.6 바람유의고도조회

Path: /api/typ02/openApi/UppMtlyInfoService/getWindLevel
파라미터: pageNo, numOfRows, dataType, year, month, station"""
        return (await self.call_endpoint('upp_mtly_info_service_get_wind_level', params, use_sample=use_sample))

    async def kma_wpf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 기상청 WindProfiler 자료 조회 / 1.1 관측자료

Path: /api/typ01/url/kma_wpf.php
파라미터: tm, stn,
mode, help"""
        return (await self.call_endpoint('kma_wpf', params, use_sample=use_sample))

    async def kma_wpf_file_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 기상청 WindProfiler 자료 다운로드 / 2.1.1 해당 시각의 파일

Path:
/api/typ01/url/kma_wpf_file_down.php
파라미터: wpf, stn, tm"""
        return (await self.call_endpoint('kma_wpf_file_down', params, use_sample=use_sample))

    async def stn_wpf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 연직바람관측장비 지점정보 조회 / 2.1 지점정보

Path: /api/typ01/url/stn_wpf.php
파라미터: tm, stn, raw,
help"""
        return (await self.call_endpoint('stn_wpf', params, use_sample=use_sample))

    async def rdr_stn_file_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 파일 목록 조회 / 1.1 레이더 지점별 파일 목록

Path: /api/typ01/url/rdr_stn_file_list.php
파라미터:
stn, rdr, tm, size"""
        return (await self.call_endpoint('rdr_stn_file_list', params, use_sample=use_sample))

    async def rdr_cmp_file_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 파일 목록 조회 / 1.2 레이더 합성파일 목록

Path: /api/typ01/url/rdr_cmp_file_list.php
파라미터: cmp,
tm"""
        return (await self.call_endpoint('rdr_cmp_file_list', params, use_sample=use_sample))

    async def rdr_cmp_inf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 레이더 합성자료 (500m해상도, 5분주기) 조회 / 2.1 HSR 합성파일 정보

Path: /api/typ01/cgi-bin/url/nph-
rdr_cmp_inf
파라미터: tm, cmp, qcd"""
        return (await self.call_endpoint('rdr_cmp_inf', params, use_sample=use_sample))

    async def rdr_cmp1_api(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 레이더 합성자료 (500m해상도, 5분주기) 조회 / 2.2.1 HSR에 마스킹처리

Path: /api/typ01/cgi-bin/url/nph-
rdr_cmp1_api
파라미터: tm, cmp, qcd, obs, map, disp"""
        return (await self.call_endpoint('rdr_cmp1_api', params, use_sample=use_sample))

    async def rdr_cmp1_api_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 레이더 합성자료 (500m해상도, 5분주기) 조회 / 2.2.2 HSR기반 1시간 누적

Path: /api/typ01/cgi-bin/url/nph-
rdr_cmp1_api
파라미터: tm, cmp, qcd, obs, acc, map, disp"""
        return (await self.call_endpoint('rdr_cmp1_api_2', params, use_sample=use_sample))

    async def wthr_radar_info_service_get_comp_cappi_qcd_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 행정구역별 레이더합성자료 조회 / 3.1 레이더합성장한반도조회

Path:
/api/typ02/openApi/WthrRadarInfoService/getCompCappiQcdAll
파라미터: pageNo, numOfRows,
dataType, dateTime, compType, dataTypeCd"""
        return (await self.call_endpoint('wthr_radar_info_service_get_comp_cappi_qcd_all', params, use_sample=use_sample))

    async def wthr_radar_info_service_get_comp_cappi_qcd_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 행정구역별 레이더합성자료 조회 / 3.2 레이더합성장행정구역조회

Path:
/api/typ02/openApi/WthrRadarInfoService/getCompCappiQcdArea
파라미터: pageNo, numOfRows,
dataType, dateTime, compType, dataTypeCd, dongCode"""
        return (await self.call_endpoint('wthr_radar_info_service_get_comp_cappi_qcd_area', params, use_sample=use_sample))

    async def rdr_latlon_api(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 레이더 합성장 격자데이터 위경도 조회 / 4.1 레이더 합성장 격자데이터 위경도 조회

Path: /api/typ01/cgi-bin/url/nph-
rdr_latlon_api
파라미터: cmp, latlon, disp"""
        return (await self.call_endpoint('rdr_latlon_api', params, use_sample=use_sample))

    async def rdr_latlon_file_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 레이더 합성장 격자데이터 위경도 조회 / 4.2 레이더 합성장 격자데이터 위경도 파일(NetCDF) 다운로드

Path:
/api/typ01/url/rdr_latlon_file_down.php
파라미터: cmp"""
        return (await self.call_endpoint('rdr_latlon_file_down', params, use_sample=use_sample))

    async def rdr_cmp_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더합성자료 다운로드 / 1.1.1 이진자료

Path: /api/typ04/url/rdr_cmp_file.php
파라미터: tm, data, cmp"""
        return (await self.call_endpoint('rdr_cmp_file', params, use_sample=use_sample))

    async def wthr_radar_info_service_get_site_cappi_qcd_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 행정구역별 레이더합성자료 조회 / 2.1 레이더지점별QCD한반도조회

Path:
/api/typ02/openApi/WthrRadarInfoService/getSiteCappiQcdAll
파라미터: pageNo, numOfRows,
dataType, dateTime, dataTypeCd, siteCode, sweep"""
        return (await self.call_endpoint('wthr_radar_info_service_get_site_cappi_qcd_all', params, use_sample=use_sample))

    async def wthr_radar_info_service_get_site_cappi_qcd_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 행정구역별 레이더합성자료 조회 / 2.2 레이더지점별QCD행정구역조회

Path:
/api/typ02/openApi/WthrRadarInfoService/getSiteCappiQcdArea
파라미터: pageNo, numOfRows,
dataType, dateTime, dataTypeCd, siteCode, sweep, dongCode"""
        return (await self.call_endpoint('wthr_radar_info_service_get_site_cappi_qcd_area', params, use_sample=use_sample))

    async def rdr_nph_rdr_cmp1_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. (그래픽) 레이더 분포도 조회 / 3.1 HSR 분포도

Path: /api/typ03/cgi/rdr/nph-rdr_cmp1_img
파라미터: tm,
cmp, qcd, obs, color, aws, acc, map, grid, legend, size, itv, zoom_level, zoom_x,
zoom_y, gov"""
        return (await self.call_endpoint('rdr_nph_rdr_cmp1_img', params, use_sample=use_sample))

    async def rdr_nph_rdr_wis_ana_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. (그래픽) 레이더 분포도 조회 / 3.2 레이더 바람장(WISSDOM) 분포도 조회

Path: /api/typ03/cgi/rdr/nph-
rdr_wis_ana_img
파라미터: tm, obs, wv, ht, map, grid, legend, size, itv, zoom_level, zoom_x,
zoom_y, gov"""
        return (await self.call_endpoint('rdr_nph_rdr_wis_ana_img', params, use_sample=use_sample))

    async def rdr_nph_rdr_obs_ta_h_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. (그래픽) 레이더 분포도 조회 / 3.3 빙결고도 분포도 조회

Path: /api/typ03/cgi/rdr/nph-rdr_obs_taH_img
파라미터: tm, obs, ta1, ta2, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov"""
        return (await self.call_endpoint('rdr_nph_rdr_obs_ta_h_img', params, use_sample=use_sample))

    async def rdr_nph_qpf_ana_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. (그래픽) 레이더 분포도 조회 / 3.4 초단기 강수예측 분포도

Path: /api/typ03/cgi/rdr/nph-qpf_ana_img
파라미터:
tm, qpf, eva, option, ef, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov"""
        return (await self.call_endpoint('rdr_nph_qpf_ana_img', params, use_sample=use_sample))

    async def rdr_nph_rdr_cmp1_imgp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 레이더 합성영상 조회(배경지도 없음) / 4.1 레이더-HSR

Path: /api/typ03/cgi/rdr/nph-rdr_cmp1_imgp
파라미터: PROJ, cmp, obs, qcd, grid, itv, tm_mode, data0, level, map, dtm, zoom_level,
zoom_rate, zoom_x, zoom_y, auto_man, mode, umove, fmove, dmove, bmove, winnum, rand,
size, an_frn, an_itv, river, road, city, gis_auto, stnname, ctrl, dataDtlCd, data1,
data2, data3, overlay, color, effect, height, qpf, ef, legend, STARTX, STARTY, ENDX,
ENDY, ZOOMLVL, selWs, tm, tm_st, tm_ed, tm2"""
        return (await self.call_endpoint('rdr_nph_rdr_cmp1_imgp', params, use_sample=use_sample))

    async def rdr_nph_rdr_wis_ana_imgp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 레이더 합성영상 조회(배경지도 없음) / 4.2 레이더-바람

Path: /api/typ03/cgi/rdr/nph-
rdr_wis_ana_imgp
파라미터: PROJ, cmp, obs, qcd, grid, itv, tm_mode, data0, level, map, dtm,
zoom_level, zoom_rate, zoom_x, zoom_y, auto_man, mode, umove, fmove, dmove, bmove,
winnum, rand, size, an_frn, an_itv, river, road, city, gis_auto, stnname, ctrl,
dataDtlCd, data1, data2, data3, overlay, color, effect, height, qpf, ef, eva, option,
legend, acc, sms, STARTX, STARTY, ENDX, ENDY, ZOOMLVL, selWs, tm, tm_st, tm_ed, tm2"""
        return (await self.call_endpoint('rdr_nph_rdr_wis_ana_imgp', params, use_sample=use_sample))

    async def rdr_nph_rdr_obs_ta_h_imgp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 레이더 합성영상 조회(배경지도 없음) / 4.3 레이더-빙결고도

Path: /api/typ03/cgi/rdr/nph-
rdr_obs_taH_imgp
파라미터: PROJ, cmp, obs, qcd, grid, itv, tm_mode, data0, level, map, dtm,
zoom_level, zoom_rate, zoom_x, zoom_y, auto_man, mode, umove, fmove, dmove, bmove,
winnum, rand, size, an_frn, an_itv, river, road, city, gis_auto, stnname, ctrl,
dataDtlCd, data1, data2, data3, overlay, color, effect, height, qpf, ef, eva, option,
legend, acc, sms, STARTX, STARTY, ENDX, ENDY, ZOOMLVL, selWs, tm, tm_st, tm_ed, tm2"""
        return (await self.call_endpoint('rdr_nph_rdr_obs_ta_h_imgp', params, use_sample=use_sample))

    async def rdr_nph_qpf_ana_imgp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 레이더 합성영상 조회(배경지도 없음) / 4.4 레이더-1H예측

Path: /api/typ03/cgi/rdr/nph-qpf_ana_imgp
파라미터: PROJ, cmp, obs, qcd, grid, itv, tm_mode, data0, level, map, dtm, zoom_level,
zoom_rate, zoom_x, zoom_y, auto_man, mode, umove, fmove, dmove, bmove, winnum, rand,
size, an_frn, an_itv, river, road, city, gis_auto, stnname, ctrl, dataDtlCd, data1,
data2, data3, overlay, color, effect, height, qpf, ef, eva, option, STARTX, STARTY,
ENDX, ENDY, ZOOMLVL, selWs, tm, tm_st, tm_ed, tm2"""
        return (await self.call_endpoint('rdr_nph_qpf_ana_imgp', params, use_sample=use_sample))

    async def rdr_uf_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 사이트 자료 조회 / 1.1 UF파일 목록

Path: /api/typ01/url/rdr_uf_list.php
파라미터: tm, dtm, stn,
qcd, disp, help"""
        return (await self.call_endpoint('rdr_uf_list', params, use_sample=use_sample))

    async def rdr_file_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 사이트 자료 조회 / 1.2 UF파일 목록과 크기

Path: /api/typ01/url/rdr_file_list.php
파라미터: rdr,
qcd, tm"""
        return (await self.call_endpoint('rdr_file_list', params, use_sample=use_sample))

    async def rdr_uf_inf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 사이트 자료 조회 / 1.3 UF 정보

Path: /api/typ01/cgi-bin/url/nph-rdr_uf_inf
파라미터: tm, stn,
qcd, help"""
        return (await self.call_endpoint('rdr_uf_inf', params, use_sample=use_sample))

    async def rdr_uf_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 사이트 자료 조회 / 1.4 UF자료-sweep

Path: /api/typ01/cgi-bin/url/nph-rdr_uf_data
파라미터:
tm, stn, qcd, vol, sw, mode, help"""
        return (await self.call_endpoint('rdr_uf_data', params, use_sample=use_sample))

    async def rdr_file_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 사이트 자료 조회 / 1.5 UF파일 다운로드

Path: /api/typ01/url/rdr_file_down.php
파라미터: rdr, stn,
qcd, tm"""
        return (await self.call_endpoint('rdr_file_down', params, use_sample=use_sample))

    async def rdr_file_down_nc(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 사이트 자료 조회 / 1.6 NC파일 다운로드

Path: /api/typ01/url/rdr_file_down_nc.php
파라미터: rdr,
stn, qcd, tm"""
        return (await self.call_endpoint('rdr_file_down_nc', params, use_sample=use_sample))

    async def rdr_site_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 레이더 사이트 자료 다운로드 / 2.1 데이터 다운로드

Path: /api/typ04/url/rdr_site_file.php
파라미터: tm,
data, stn"""
        return (await self.call_endpoint('rdr_site_file', params, use_sample=use_sample))

    async def rdr_cmp_aws_pt_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 AWS 지점별 합성자료 조회 / 1.1 지점별

Path: /api/typ01/cgi-bin/url/nph-rdr_cmp_aws_pt_data
파라미터: tm1, tm2, itv, qcd, cmp, stn, help"""
        return (await self.call_endpoint('rdr_cmp_aws_pt_data', params, use_sample=use_sample))

    async def rdr_cmp_aws_all_pt_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 AWS 지점별 합성자료 조회 / 1.2 지점모두

Path: /api/typ01/cgi-bin/url/nph-
rdr_cmp_aws_all_pt_data
파라미터: tm, qcd, cmp, help"""
        return (await self.call_endpoint('rdr_cmp_aws_all_pt_data', params, use_sample=use_sample))

    async def lgt_kma_np1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 낙뢰 원시자료 조회 / 1.1 낙뢰관측 조회(관측기간: 1988.08.15~1998.02.07)

Path:
/api/typ01/url/lgt_kma_np1.php
파라미터: tm1, tm2, help"""
        return (await self.call_endpoint('lgt_kma_np1', params, use_sample=use_sample))

    async def lgt_kma_np2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 낙뢰 원시자료 조회 / 1.2 낙뢰관측 조회(관측기간: 1998.2.7. ~ 2001.12.31.)

Path:
/api/typ01/url/lgt_kma_np2.php
파라미터: tm1, tm2, help"""
        return (await self.call_endpoint('lgt_kma_np2', params, use_sample=use_sample))

    async def lgt_kma_np3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 낙뢰 원시자료 조회 / 1.3 낙뢰관측 조회(관측기간: 2002.01.01~2019.06.14)

Path:
/api/typ01/url/lgt_kma_np3.php
파라미터: tm1, tm2, help"""
        return (await self.call_endpoint('lgt_kma_np3', params, use_sample=use_sample))

    async def lgt_kma_nx1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 낙뢰 원시자료 조회 / 1.4 낙뢰관측 조회(관측기간: 2015.04.01~)

Path: /api/typ01/url/lgt_kma_nx1.php
파라미터: tm1, tm2, help"""
        return (await self.call_endpoint('lgt_kma_nx1', params, use_sample=use_sample))

    async def lgt_pnt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 낙뢰 탐지자료 조회 / 2.1.1 특정시간에서 전후 일정시간내

Path: /api/typ01/url/lgt_pnt.php
파라미터: tm, itv"""
        return (await self.call_endpoint('lgt_pnt', params, use_sample=use_sample))

    async def lgt_pnt_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 낙뢰 탐지자료 조회 / 2.1.2 특정 위경도에서 반경km 이내, 지면 낙뢰만

Path: /api/typ01/url/lgt_pnt.php
파라미터:
tm, itv, lon, lat, range"""
        return (await self.call_endpoint('lgt_pnt_2', params, use_sample=use_sample))

    async def lgt_pnt_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 낙뢰 탐지자료 조회 / 2.1.3 특정 위경도에서 반경km 이내, 낙뢰+번개

Path: /api/typ01/url/lgt_pnt.php
파라미터:
tm, itv, lon, lat, range, gc"""
        return (await self.call_endpoint('lgt_pnt_3', params, use_sample=use_sample))

    async def lgt_stn(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 낙뢰 관측지점별 횟수 조회

Path: /api/typ01/url/lgt_stn.php
파라미터: tp, tm, range"""
        return (await self.call_endpoint('lgt_stn', params, use_sample=use_sample))

    async def lgt_nph_lgt_str_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 낙뢰 분포도 조회

Path: /api/typ03/cgi/lgt/nph-lgt_str_img
파라미터: obs, tm, val, stn,
obj, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov"""
        return (await self.call_endpoint('lgt_nph_lgt_str_img', params, use_sample=use_sample))

    async def lgt_nph_lgt_ana_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 낙뢰 분포도 조회

Path: /api/typ03/cgi/lgt/nph-lgt_ana_img
파라미터: obs, tm, val, stn,
obj, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov"""
        return (await self.call_endpoint('lgt_nph_lgt_ana_img', params, use_sample=use_sample))

    async def lgt_nph_lgt_dst_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 낙뢰 분포도 조회

Path: /api/typ03/cgi/lgt/nph-lgt_dst_img
파라미터: obs, tm, val, stn,
obj, map, grid, legend, size, itv, zoom_level, zoom_x, zoom_y, gov"""
        return (await self.call_endpoint('lgt_nph_lgt_dst_img', params, use_sample=use_sample))

    async def lgt_admndst_cnt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 행정구역별 낙뢰 발생정보 조회 / 5.1 낙뢰 발생정보 조회서비스

Path: /api/typ01/url/lgt_admndst_cnt.php
파라미터:
admdst_dv, unit, interval, tm, disp, help"""
        return (await self.call_endpoint('lgt_admndst_cnt', params, use_sample=use_sample))

    async def wethr_basic_info_service_get_radar_obs_stn(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 레이더 관측지점 정보 조회 / 1.1 레이더관측지점정보조회

Path:
/api/typ02/openApi/WethrBasicInfoService/getRadarObsStn
파라미터: pageNo, numOfRows,
dataType"""
        return (await self.call_endpoint('wethr_basic_info_service_get_radar_obs_stn', params, use_sample=use_sample))

    async def nr016_fd_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 천리안 2A호 기본관측자료 조회 / 1.1 데이터 다운로드

Path: /api/typ05/api/GK2A/LE1B/NR016/FD/data
파라미터:
date"""
        return (await self.call_endpoint('nr016_fd_data', params, use_sample=use_sample))

    async def sw038_tp_data_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 천리안 2A호 기본관측자료 조회 / 1.2 데이터 목록 조회

Path: /api/typ05/api/GK2A/LE1B/SW038/TP/dataList
파라미터: sDate, eDate"""
        return (await self.call_endpoint('sw038_tp_data_list', params, use_sample=use_sample))

    async def vi004_ea_image(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 천리안 2A호 기본관측자료 조회 / 1.3 이미지 다운로드

Path: /api/typ05/api/GK2A/LE1B/VI004/EA/image
파라미터:
date"""
        return (await self.call_endpoint('vi004_ea_image', params, use_sample=use_sample))

    async def vi005_fd_image_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 천리안 2A호 기본관측자료 조회 / 1.4 이미지 목록 조회

Path: /api/typ05/api/GK2A/LE1B/VI005/FD/imageList
파라미터: sDate, eDate"""
        return (await self.call_endpoint('vi005_fd_image_list', params, use_sample=use_sample))

    async def ci_ela_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 천리안 2A호 기상산출물 조회 / 2.1 데이터 다운로드

Path: /api/typ05/api/GK2A/LE2/CI/ELA/data
파라미터: date"""
        return (await self.call_endpoint('ci_ela_data', params, use_sample=use_sample))

    async def so2_d_ko_data_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 천리안 2A호 기상산출물 조회 / 2.2 데이터 목록 조회

Path: /api/typ05/api/GK2A/LE2/SO2D/KO/dataList
파라미터: sDate, eDate"""
        return (await self.call_endpoint('so2_d_ko_data_list', params, use_sample=use_sample))

    async def cld_ea_image(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 천리안 2A호 기상산출물 조회 / 2.3 이미지 다운로드

Path: /api/typ05/api/GK2A/LE2/CLD/EA/image
파라미터:
date"""
        return (await self.call_endpoint('cld_ea_image', params, use_sample=use_sample))

    async def rr_ea_image_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 천리안 2A호 기상산출물 조회 / 2.4 이미지 목록 조회

Path: /api/typ05/api/GK2A/LE2/RR/EA/imageList
파라미터:
sDate, eDate"""
        return (await self.call_endpoint('rr_ea_image_list', params, use_sample=use_sample))

    async def pd_e_1_m_na_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 천리안 2A호 우주기상정보 조회 / 3.1 데이터 다운로드

Path: /api/typ05/api/GK2A/LV1/PD-E-1M/NA/data
파라미터:
date"""
        return (await self.call_endpoint('pd_e_1_m_na_data', params, use_sample=use_sample))

    async def pd_e_1_m_na_data_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 천리안 2A호 우주기상정보 조회 / 3.2 데이터 목록 조회

Path: /api/typ05/api/GK2A/LV1/PD-E-1M/NA/dataList
파라미터: sDate, eDate"""
        return (await self.call_endpoint('pd_e_1_m_na_data_list', params, use_sample=use_sample))

    async def sat_nph_sat_ana_txt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 천리안 2A호 산불 관련(산불탐지, 산불위험도) 자료 조회 / 4.1 텍스트

Path: /api/typ01/cgi-bin/sat/nph-
sat_ana_txt
파라미터: tm, obs, help"""
        return (await self.call_endpoint('sat_nph_sat_ana_txt', params, use_sample=use_sample))

    async def sat_nph_sat_ana_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 천리안 2A호 산불 관련(산불탐지, 산불위험도) 자료 조회 / 4.2 이미지

Path: /api/typ01/cgi-bin/sat/nph-
sat_ana_img
파라미터: obs, tm, size, sat, map, xp, yp, zoom, scn"""
        return (await self.call_endpoint('sat_nph_sat_ana_img', params, use_sample=use_sample))

    async def sat_file_down2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 천리안 2A호 산불 관련(산불탐지, 산불위험도) 자료 조회 / 4.3.1 이진 파일 다운로드(NetCDF)

Path:
/api/typ01/url/sat_file_down2.php
파라미터: lvl, dat, are, tm, typ"""
        return (await self.call_endpoint('sat_file_down2', params, use_sample=use_sample))

    async def sat_file_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 천리안 2호 위성 데이터 파일 목록 조회 / 5.1 천리안 2A호 목록

Path: /api/typ01/url/sat_file_list.php
파라미터:
sat, vars, area, fmt, tm, size, filter"""
        return (await self.call_endpoint('sat_file_list', params, use_sample=use_sample))

    async def sat_file_down2_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 천리안2A 이진 파일 다운로드 / 6.1.1 천리안2A 기본관측자료 이진 파일(NetCDF) 내려받기

Path:
/api/typ01/url/sat_file_down2.php
파라미터: typ, lvl, are, chn, tm"""
        return (await self.call_endpoint('sat_file_down2_2', params, use_sample=use_sample))

    async def sat_file_down2_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 천리안2A 이진 파일 다운로드 / 6.1.2 천리안2A 기상산출물 이진 파일(NetCDF) 내려받기

Path:
/api/typ01/url/sat_file_down2.php
파라미터: typ, lvl, are, dat, tm"""
        return (await self.call_endpoint('sat_file_down2_3', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2acla_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.1 천리안위성2A호 구름분석 행정구역조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2aclaArea
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType, dongCode"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2acla_area', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2adcoew_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.2 천리안위성2A호 주간구름산출물 행정구역조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2adcoewArea
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType, dongCode"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2adcoew_area', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2afog_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.3 천리안위성2A호 안개 행정구역조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2afogArea
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType, dongCode"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2afog_area', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2aapps_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.4 천리안위성2A호 에어로졸 산출물 행정구역조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2aappsArea
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType, dongCode"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2aapps_area', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2acld_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.5 천리안위성2A호 구름탐지 행정구역조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2acldArea
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType, dongCode"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2acld_area', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2acla_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.6 천리안위성2A호 구름분석 한반도조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2aclaAll
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2acla_all', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2adcoew_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.7 천리안위성2A호 주간구름 산출물 한반도조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2adcoewAll
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2adcoew_all', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2afog_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.8 천리안위성2A호 안개 한반도조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2afogAll
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2afog_all', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2aapps_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.9 천리안위성2A호 에어로졸 산출물 한반도조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2aappsAll
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2aapps_all', params, use_sample=use_sample))

    async def cloud_satlit_info_service_get_gk2acld_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 위성자료 기상산출물 경량화 조회 / 7.10 천리안위성2A호 구름탐지 한반도조회

Path:
/api/typ02/openApi/CloudSatlitInfoService/getGk2acldAll
파라미터: pageNo, numOfRows,
dataType, dateTime, resultType"""
        return (await self.call_endpoint('cloud_satlit_info_service_get_gk2acld_all', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_ir_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.1 천리안위성2A호적외한반도조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aIrAll
파라미터: pageNo, numOfRows, dataType,
dateTime, waveType, unitType"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_ir_all', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_nr_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.2 천리안위성2A호근적외한반도조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aNrAll
파라미터: pageNo, numOfRows, dataType,
dateTime, waveType, unitType"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_nr_all', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_sw_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.3 천리안위성2A호단파적외한반도조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aSwAll
파라미터: pageNo, numOfRows, dataType,
dateTime, waveType, unitType"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_sw_all', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_vi_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.4 천리안위성2A호가시한반도조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aViAll
파라미터: pageNo, numOfRows, dataType,
dateTime, waveType, unitType"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_vi_all', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_wv_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.5 천리안위성2A호수증기한반도조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aWvAll
파라미터: pageNo, numOfRows, dataType,
dateTime, waveType, unitType"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_wv_all', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_ir_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.6 천리안위성2A호적외행정구역조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aIrArea
파라미터: pageNo, numOfRows,
dataType, dateTime, waveType, unitType, dongCode"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_ir_area', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_nr_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.7 천리안위성2A호근적외행정구역조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aNrArea
파라미터: pageNo, numOfRows,
dataType, dateTime, waveType, unitType, dongCode"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_nr_area', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_sw_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.8 천리안위성2A호단파적외행정구역조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aSwArea
파라미터: pageNo, numOfRows,
dataType, dateTime, waveType, unitType, dongCode"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_sw_area', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_vi_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.9 천리안위성2A호가시행정구역조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aViArea
파라미터: pageNo, numOfRows,
dataType, dateTime, waveType, unitType, dongCode"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_vi_area', params, use_sample=use_sample))

    async def wthr_satlit_info_service_get_gk2a_wv_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 위성자료 기본 관측자료 경량화 조회 / 8.10 천리안위성2A호수증기행정구역조회

Path:
/api/typ02/openApi/WthrSatlitInfoService/getGk2aWvArea
파라미터: pageNo, numOfRows,
dataType, dateTime, waveType, unitType, dongCode"""
        return (await self.call_endpoint('wthr_satlit_info_service_get_gk2a_wv_area', params, use_sample=use_sample))

    async def sat_nph_gk2a_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. (그래픽) 천리안 2A 분포도

Path: /api/typ03/cgi/sat/nph-gk2a_img
파라미터: tm, obs, map, grid,
legend, size, itv, zoom_level, zoom_x, zoom_y, gov"""
        return (await self.call_endpoint('sat_nph_gk2a_img', params, use_sample=use_sample))

    async def sat_nph_gk2a_imgp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. (그래픽) 천리안 2A호 분포도 조회(배경지도 없음) / 10.1 천리안2A(IR2

Path: /api/typ03/cgi/sat/nph-
gk2a_imgp
파라미터: PROJ, cmp, obs, qcd, grid, itv, tm_mode, data0, level, map, dtm,
zoom_level, zoom_rate, zoom_x, zoom_y, auto_man, mode, umove, fmove, dmove, bmove,
winnum, rand, size, an_frn, an_itv, river, road, city, gis_auto, stnname, ctrl,
dataDtlCd, data1, data2, data3, overlay, color, effect, height, qpf, ef, band1, legend,
scn, STARTX, STARTY, ENDX, ENDY, ZOOMLVL, selWs, tm, tm_st, tm_ed, tm2"""
        return (await self.call_endpoint('sat_nph_gk2a_imgp', params, use_sample=use_sample))

    async def gk2a_latlon_api(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. 천리안 2A호 격자데이터 위경도 조회 / 11.1 천리안 2A호 격자데이터 위경도 조회

Path: /api/typ01/cgi-bin/url/nph-
gk2a_latlon_api
파라미터: area, grid, latlon, disp"""
        return (await self.call_endpoint('gk2a_latlon_api', params, use_sample=use_sample))

    async def gk2a_latlon_file_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. 천리안 2A호 격자데이터 위경도 조회 / 11.2 천리안2A호 격자데이터 위경도 파일(NetCDF) 다운로드

Path:
/api/typ01/url/gk2a_latlon_file_down.php
파라미터: area, grid"""
        return (await self.call_endpoint('gk2a_latlon_file_down', params, use_sample=use_sample))

    async def vi004_ea_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """천리안 2A호 기본관측자료 조회 / /api/GK2A/LE1B/*/*/data

Path:
/api/typ05/api/GK2A/LE1B/VI004/EA/data
파라미터: date"""
        return (await self.call_endpoint('vi004_ea_data', params, use_sample=use_sample))

    async def vi004_ea_data_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """천리안 2A호 기본관측자료 조회 / /api/GK2A/LE1B/*/*/dataList

Path:
/api/typ05/api/GK2A/LE1B/VI004/EA/dataList
파라미터: sDate, eDate"""
        return (await self.call_endpoint('vi004_ea_data_list', params, use_sample=use_sample))

    async def vi004_ea_image_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """천리안 2A호 기본관측자료 조회 / /api/GK2A/LE1B/*/*/imageList

Path:
/api/typ05/api/GK2A/LE1B/VI004/EA/imageList
파라미터: sDate, eDate"""
        return (await self.call_endpoint('vi004_ea_image_list', params, use_sample=use_sample))

    async def sat_file_list_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 천리안 1호 위성 데이터 파일 목록 조회 / 1.1 천리안 1호 목록

Path: /api/typ01/url/sat_file_list.php
파라미터:
sat, fmt, tm"""
        return (await self.call_endpoint('sat_file_list_2', params, use_sample=use_sample))

    async def sat_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 천리안 이진자료 조회 / 2.1 천리안

Path: /api/typ01/cgi-bin/url/nph-sat_data
파라미터: sat, chn, tm,
help"""
        return (await self.call_endpoint('sat_data', params, use_sample=use_sample))

    async def coms_pnt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 천리안 지점별 채널값 자료 조회 / 3.1 1개 위치, 1개 채널

Path: /api/typ01/cgi-bin/url/nph-coms_pnt
파라미터:
tm1, tm2, obs, lon, lat, help"""
        return (await self.call_endpoint('coms_pnt', params, use_sample=use_sample))

    async def coms_pnt_vars(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 천리안 지점별 채널값 자료 조회 / 3.2 1개 위치, 모든 채널, 시간이 걸림

Path: /api/typ01/url/coms_pnt_vars.php
파라미터: tm1, tm2, lon, lat, help"""
        return (await self.call_endpoint('coms_pnt_vars', params, use_sample=use_sample))

    async def coms_stns(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 천리안 지점별 채널값 자료 조회 / 3.3 여러 지점, 1개 채널

Path: /api/typ01/cgi-bin/url/nph-coms_stns
파라미터: tm1, tm2, obs, stn, help"""
        return (await self.call_endpoint('coms_stns', params, use_sample=use_sample))

    async def coms_stns_vars(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 천리안 지점별 채널값 자료 조회 / 3.4 여러 지점, 모든 채널, 시간이 걸림

Path: /api/typ01/url/coms_stns_vars.php
파라미터: tm1, tm2, stn, help"""
        return (await self.call_endpoint('coms_stns_vars', params, use_sample=use_sample))

    async def coms_stn_ca(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 천리안 기상관측지점별 운량자료 조회

Path: /api/typ01/cgi-bin/url/nph-coms_stn_ca
파라미터: tm, range,
help"""
        return (await self.call_endpoint('coms_stn_ca', params, use_sample=use_sample))

    async def sat_coms_obs_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 천리안 1호 기본 관측자료 조회 / 5.1.1 적외

Path: /api/typ04/url/sat_coms_obs_file.php
파라미터: tm,
ch, map"""
        return (await self.call_endpoint('sat_coms_obs_file', params, use_sample=use_sample))

    async def eqk_now(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지진정보(최근의 지진정보) 조회

Path: /api/typ01/url/eqk_now.php
파라미터: tm, disp, help"""
        return (await self.call_endpoint('eqk_now', params, use_sample=use_sample))

    async def eqk_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 지진목록(임의기간의 지진정보) 조회

Path: /api/typ01/url/eqk_list.php
파라미터: tm1, tm2, disp, help"""
        return (await self.call_endpoint('eqk_list', params, use_sample=use_sample))

    async def eqk_info_service_get_eqk_msg_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지진통보문 조회 / 3.1 지진통보문 목록조회

Path: /api/typ02/openApi/EqkInfoService/getEqkMsgList
파라미터: pageNo, numOfRows, dataType, fromTmFc, toTmFc"""
        return (await self.call_endpoint('eqk_info_service_get_eqk_msg_list', params, use_sample=use_sample))

    async def eqk_info_service_get_eqk_msg(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 지진통보문 조회 / 3.2 지진통보문조회

Path: /api/typ02/openApi/EqkInfoService/getEqkMsg
파라미터:
pageNo, numOfRows, dataType, fromTmFc, toTmFc"""
        return (await self.call_endpoint('eqk_info_service_get_eqk_msg', params, use_sample=use_sample))

    async def eqk_url_new_noti_eqk(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 국내·외 지진정보 조회 / 4.1.1 최근 발표 정보·속보(마지막 발표된 지진정보)

Path:
/api/typ09/url/eqk/urlNewNotiEqk.do
파라미터: orderTy, orderCm"""
        return (await self.call_endpoint('eqk_url_new_noti_eqk', params, use_sample=use_sample))

    async def eqk_url_new_noti_eqk_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 국내·외 지진정보 조회 / 4.1.2 기간별 조건별 조회

Path: /api/typ09/url/eqk/urlNewNotiEqk.do
파라미터:
orderTy, frDate, laDate, msgCode, cntDiv, arDiv, eqArCd, nkDiv"""
        return (await self.call_endpoint('eqk_url_new_noti_eqk_2', params, use_sample=use_sample))

    async def eqk_url_sec_eqk_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 경주, 포항 지진 조회 / 5.1.1 경주지역 지진정보

Path: /api/typ09/url/eqk/urlSecEqkList.do
파라미터:
orderTy, mTeqId, frDate, laDate, afDiv, frMagMl, laMagMl, type"""
        return (await self.call_endpoint('eqk_url_sec_eqk_list', params, use_sample=use_sample))

    async def tsnm_url_tsnm_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지진해일정보 조회 / 1.1.1 최근 발표 정보(마지막 발표된 지진해일정보)

Path: /api/typ09/url/tsnm/urlTsnmList.do
파라미터: orderTy, orderCm"""
        return (await self.call_endpoint('tsnm_url_tsnm_list', params, use_sample=use_sample))

    async def tsnm_url_tsnm_list_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 지진해일정보 조회 / 1.1.2 지진해일 기간별 조회

Path: /api/typ09/url/tsnm/urlTsnmList.do
파라미터:
orderTy, frDate, laDate"""
        return (await self.call_endpoint('tsnm_url_tsnm_list_2', params, use_sample=use_sample))

    async def eqk_info_service_get_tsunami_msg_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 지진해일통보문 조회 / 2.1 지진해일통보문 목록조회

Path:
/api/typ02/openApi/EqkInfoService/getTsunamiMsgList
파라미터: pageNo, numOfRows, dataType,
fromTmFc, toTmFc"""
        return (await self.call_endpoint('eqk_info_service_get_tsunami_msg_list', params, use_sample=use_sample))

    async def eqk_info_service_get_tsunami_msg(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 지진해일통보문 조회 / 2.2 지진해일통보문조회

Path: /api/typ02/openApi/EqkInfoService/getTsunamiMsg
파라미터: pageNo, numOfRows, dataType, fromTmFc, toTmFc"""
        return (await self.call_endpoint('eqk_info_service_get_tsunami_msg', params, use_sample=use_sample))

    async def volc_select_volc_info_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 국내·외 화산정보 조회 / 1.1.1 최근 발표 정보(마지막 발표된 화산정보)

Path:
/api/typ09/url/volc/selectVolcInfoList.do
파라미터: orderTy, orderCm"""
        return (await self.call_endpoint('volc_select_volc_info_list', params, use_sample=use_sample))

    async def volc_select_volc_info_list_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 국내·외 화산정보 조회 / 1.1.2 화산정보 기간별 조회

Path: /api/typ09/url/volc/selectVolcInfoList.do
파라미터: orderTy, frDate, laDate"""
        return (await self.call_endpoint('volc_select_volc_info_list_2', params, use_sample=use_sample))

    async def typ_lst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 태풍정보(기상청 발표) 조회 / 1.1 태풍목록

Path: /api/typ01/url/typ_lst.php
파라미터: YY, disp, help"""
        return (await self.call_endpoint('typ_lst', params, use_sample=use_sample))

    async def typ_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 태풍정보(기상청 발표) 조회 / 1.2 태풍정보+예측

Path: /api/typ01/url/typ_data.php
파라미터: YY, typ, seq,
mode, disp, help"""
        return (await self.call_endpoint('typ_data', params, use_sample=use_sample))

    async def typ_now(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 태풍정보(기상청 발표) 조회 / 1.3 태풍정보+예측(시점기준)

Path: /api/typ01/url/typ_now.php
파라미터: tm, mode,
disp, help"""
        return (await self.call_endpoint('typ_now', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_typhoon_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 우리나라에 영향을 미친 태풍 조회 / 2.1 우리나라에 영향을 미친 태풍조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getTyphoonList
파라미터: pageNo, numOfRows,
dataType, year"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_typhoon_list', params, use_sample=use_sample))

    async def td_lst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 열대성저기압정보(기상청 발표) 조회 / 1.1 TD목록

Path: /api/typ01/url/td_lst.php
파라미터: YY, disp, help"""
        return (await self.call_endpoint('td_lst', params, use_sample=use_sample))

    async def td_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 열대성저기압정보(기상청 발표) 조회 / 1.2 TD정보+예측

Path: /api/typ01/url/td_data.php
파라미터: YY, td,
seq, mode, disp, help"""
        return (await self.call_endpoint('td_data', params, use_sample=use_sample))

    async def td_now(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 열대성저기압정보(기상청 발표) 조회 / 1.3 TD정보+예측(시점기준)

Path: /api/typ01/url/td_now.php
파라미터: tm,
mode, disp, help"""
        return (await self.call_endpoint('td_now', params, use_sample=use_sample))

    async def typ_besttrack(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 베스트트랙 조회 / 1.1 태풍 베스트트랙

Path: /api/typ01/url/typ_besttrack.php
파라미터: year, grade,
tcid, help"""
        return (await self.call_endpoint('typ_besttrack', params, use_sample=use_sample))

    async def nwp_vars_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 수치모델 경량화 다운로드(예측시간+변수+고도별) / 1.1.1 UM모델 다운로드

Path: /api/typ06/url/nwp_vars_down.php
파라미터: nwp, sub, vars, pres, tmfc, ef, dataType"""
        return (await self.call_endpoint('nwp_vars_down', params, use_sample=use_sample))

    async def kim_grib_xy_txt1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 한국형수치예보모델(KIM) 자료 조회 / 2.1.1 해당 고도의 2차원 단일면 자료

Path: /api/typ06/cgi-bin/url/nph-
kim_grib_xy_txt1
파라미터: group, nwp, data, varn, level, tmfc, hf, disp"""
        return (await self.call_endpoint('kim_grib_xy_txt1', params, use_sample=use_sample))

    async def kim_grib_xz_txt1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 한국형수치예보모델(KIM) 자료 조회 / 2.2.1 단면도

Path: /api/typ06/cgi-bin/url/nph-kim_grib_xz_txt1
파라미터: group, nwp, data, varn, lvl_lst, tmfc, hf, lon1, lat1, lon2, lat2, disp"""
        return (await self.call_endpoint('kim_grib_xz_txt1', params, use_sample=use_sample))

    async def kim_grib_xz_txt1_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 한국형수치예보모델(KIM) 자료 조회 / 2.2.2 특정 고도의 단면값

Path: /api/typ06/cgi-bin/url/nph-
kim_grib_xz_txt1
파라미터: group, nwp, data, varn, lvl_lst, tmfc, hf, map, lon1, lat1, lon2,
lat2, disp"""
        return (await self.call_endpoint('kim_grib_xz_txt1_2', params, use_sample=use_sample))

    async def kim_grib_pt_txt1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 한국형수치예보모델(KIM) 자료 조회 / 2.3.1 임의 격자점

Path: /api/typ06/cgi-bin/url/nph-
kim_grib_pt_txt1
파라미터: group, nwp, data, varn, tmfc, hf, X, Y, disp, help"""
        return (await self.call_endpoint('kim_grib_pt_txt1', params, use_sample=use_sample))

    async def kim_grib_pt_txt1_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 한국형수치예보모델(KIM) 자료 조회 / 2.3.2 임의 고도, 임의 위경도

Path: /api/typ06/cgi-bin/url/nph-
kim_grib_pt_txt1
파라미터: group, nwp, data, varn, tmfc, hf, lon, lat, level, help"""
        return (await self.call_endpoint('kim_grib_pt_txt1_2', params, use_sample=use_sample))

    async def kim_grib_pt_tmfc(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 한국형수치예보모델(KIM) 자료 조회 / 2.4 임의 격자점의 시계열자료(발표시간 기준)

Path:
/api/typ06/url/kim_grib_pt_tmfc.php
파라미터: group, nwp, data, varn, tmfc, ef, X, Y, level,
help"""
        return (await self.call_endpoint('kim_grib_pt_tmfc', params, use_sample=use_sample))

    async def kim_grib_pt_tmef(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 한국형수치예보모델(KIM) 자료 조회 / 2.5 임의 격자점의 시계열자료(발효시간 기준)

Path:
/api/typ06/url/kim_grib_pt_tmef.php
파라미터: group, nwp, data, varn, tmef, lon, lat, level,
help"""
        return (await self.call_endpoint('kim_grib_pt_tmef', params, use_sample=use_sample))

    async def kim_model_info_service_get_kim_ldaps_unis_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 한국형수치예보모델(KIM) 지역·국지예보모델(한반도·행정구역) 조회 / 3.1 국지예보모델단일면한반도조회

Path:
/api/typ02/openApi/KIMModelInfoService/getKIMLdapsUnisAll
파라미터: baseTime, leadHour,
dataTypeCd, dataType"""
        return (await self.call_endpoint('kim_model_info_service_get_kim_ldaps_unis_all', params, use_sample=use_sample))

    async def kim_model_info_service_get_kim_rdaps_unis_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 한국형수치예보모델(KIM) 지역·국지예보모델(한반도·행정구역) 조회 / 3.2 지역예보모델단일면한반도조회

Path:
/api/typ02/openApi/KIMModelInfoService/getKIMRdapsUnisAll
파라미터: baseTime, leadHour,
dataTypeCd, dataType"""
        return (await self.call_endpoint('kim_model_info_service_get_kim_rdaps_unis_all', params, use_sample=use_sample))

    async def kim_model_info_service_get_kim_ldaps_unis_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 한국형수치예보모델(KIM) 지역·국지예보모델(한반도·행정구역) 조회 / 3.3 국지예보모델단일면행정구역조회

Path:
/api/typ02/openApi/KIMModelInfoService/getKIMLdapsUnisArea
파라미터: baseTime, dataTypeCd,
dataType, dongCode"""
        return (await self.call_endpoint('kim_model_info_service_get_kim_ldaps_unis_area', params, use_sample=use_sample))

    async def kim_model_info_service_get_kim_rdaps_unis_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 한국형수치예보모델(KIM) 지역·국지예보모델(한반도·행정구역) 조회 / 3.4 지역예보모델단일면행정구역조회

Path:
/api/typ02/openApi/KIMModelInfoService/getKIMRdapsUnisArea
파라미터: baseTime, dataTypeCd,
dataType, dongCode"""
        return (await self.call_endpoint('kim_model_info_service_get_kim_rdaps_unis_area', params, use_sample=use_sample))

    async def kim_nc_xy_txt1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 한국형수치예보모델(KIM) 자료 조회 (12km, ~2025.11.25.) / 4.1.1 전체영역

Path: /api/typ06/cgi-
bin/url/nph-kim_nc_xy_txt1
파라미터: group, nwp, data, name, map, tmfc, hf, disp, help,
level"""
        return (await self.call_endpoint('kim_nc_xy_txt1', params, use_sample=use_sample))

    async def kim_nc_xy_txt1_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 한국형수치예보모델(KIM) 자료 조회 (12km, ~2025.11.25.) / 4.1.2 일부 격자영역

Path: /api/typ06/cgi-
bin/url/nph-kim_nc_xy_txt1
파라미터: group, nwp, data, name, map, sub, sm, tmfc, hf, disp,
help, level"""
        return (await self.call_endpoint('kim_nc_xy_txt1_2', params, use_sample=use_sample))

    async def kim_nc_pt_txt1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 한국형수치예보모델(KIM) 자료 조회 (12km, ~2025.11.25.) / 4.2.1 임의 격자점의 자료

Path: /api/typ06/cgi-
bin/url/nph-kim_nc_pt_txt1
파라미터: group, nwp, data, name, tmfc, hf, disp, help, X, Y"""
        return (await self.call_endpoint('kim_nc_pt_txt1', params, use_sample=use_sample))

    async def kim_nc_pt_txt1_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 한국형수치예보모델(KIM) 자료 조회 (12km, ~2025.11.25.) / 4.2.2 임의 위경도의 자료

Path: /api/typ06/cgi-
bin/url/nph-kim_nc_pt_txt1
파라미터: group, nwp, data, name, tmfc, hf, disp, help, lat, lon"""
        return (await self.call_endpoint('kim_nc_pt_txt1_2', params, use_sample=use_sample))

    async def kim_nc_xy_txt2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 한국형수치예보모델(KIM) 자료 조회 (8km, 2025.8.26.~) / 5.1.1 전체영역

Path: /api/typ01/cgi-
bin/url/nph-kim_nc_xy_txt2
파라미터: group, nwp, data, name, map, tmfc, hf, disp, help,
level"""
        return (await self.call_endpoint('kim_nc_xy_txt2', params, use_sample=use_sample))

    async def kim_nc_xy_txt2_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 한국형수치예보모델(KIM) 자료 조회 (8km, 2025.8.26.~) / 5.1.2 일부 격자영역

Path: /api/typ01/cgi-
bin/url/nph-kim_nc_xy_txt2
파라미터: group, nwp, data, name, map, sub, sm, tmfc, hf, disp,
help, level"""
        return (await self.call_endpoint('kim_nc_xy_txt2_2', params, use_sample=use_sample))

    async def kim_nc_pt_txt2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 한국형수치예보모델(KIM) 자료 조회 (8km, 2025.8.26.~) / 5.2.1 임의 격자점의 자료

Path: /api/typ01/cgi-
bin/url/nph-kim_nc_pt_txt2
파라미터: group, nwp, data, name, tmfc, hf, disp, help, X, Y"""
        return (await self.call_endpoint('kim_nc_pt_txt2', params, use_sample=use_sample))

    async def kim_nc_pt_txt2_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 한국형수치예보모델(KIM) 자료 조회 (8km, 2025.8.26.~) / 5.2.2 임의 위경도의 자료

Path: /api/typ01/cgi-
bin/url/nph-kim_nc_pt_txt2
파라미터: group, nwp, data, name, tmfc, hf, disp, help, lat, lon"""
        return (await self.call_endpoint('kim_nc_pt_txt2_2', params, use_sample=use_sample))

    async def marine_large_zone(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 해구별 예측데이터 조회 / 6.1.1 대해구별 예측데이터 조회(단일 대해구)

Path:
/api/typ06/url/marine_large_zone.php
파라미터: tma_fc, tma_ef, Lzone, help, disp"""
        return (await self.call_endpoint('marine_large_zone', params, use_sample=use_sample))

    async def marine_small_zone(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 해구별 예측데이터 조회 / 6.2.1 소해구별 예측데이터 조회서비스(단일 대해구, 단일 소해구)

Path:
/api/typ06/url/marine_small_zone.php
파라미터: tma_fc, tma_ef, Lzone, Szone, disp, help"""
        return (await self.call_endpoint('marine_small_zone', params, use_sample=use_sample))

    async def nwp_latlon_api(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 수치예보모델 격자데이터 위경도 조회 / 7.1 수치예보모델 격자데이터 위경도 조회

Path: /api/typ01/cgi-bin/url/nph-
nwp_latlon_api
파라미터: nwp, latlon, disp"""
        return (await self.call_endpoint('nwp_latlon_api', params, use_sample=use_sample))

    async def nwp_latlon_file_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 수치예보모델 격자데이터 위경도 조회 / 7.2 수치예보모델 격자데이터 위경도 파일(NetCDF) 다운로드

Path:
/api/typ01/url/nwp_latlon_file_down.php
파라미터: nwp"""
        return (await self.call_endpoint('nwp_latlon_file_down', params, use_sample=use_sample))

    async def nwp_header(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 수치모델 GRIB파일 격자 및 변수 참고 정보 / 8.1 수치모델 GRIB파일 격자 및 변수 참고 정보 조회 서비스

Path:
/api/typ06/cgi-bin/url/nph-nwp_header
파라미터: model, nwp, sub, tmfc, ef, help"""
        return (await self.call_endpoint('nwp_header', params, use_sample=use_sample))

    async def um_grib_xy_txt1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.1.1 해당 고도의 2차원 자료

Path: /api/typ06/cgi-bin/url/nph-
um_grib_xy_txt1
파라미터: group, nwp, data, varn, level, tmfc, hf, disp"""
        return (await self.call_endpoint('um_grib_xy_txt1', params, use_sample=use_sample))

    async def um_grib_xy_txt1_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.1.2 일부 격자영역만

Path: /api/typ06/cgi-bin/url/nph-
um_grib_xy_txt1
파라미터: group, nwp, data, varn, level, map, sub, sm, tmfc, hf, disp"""
        return (await self.call_endpoint('um_grib_xy_txt1_2', params, use_sample=use_sample))

    async def um_grib_xy_txt1_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.1.3 UMRG영역의 층후

Path: /api/typ06/cgi-bin/url/nph-
um_grib_xy_txt1
파라미터: group, nwp, data, varn, level, map, sm, tmfc, hf, disp"""
        return (await self.call_endpoint('um_grib_xy_txt1_3', params, use_sample=use_sample))

    async def um_grib_xz_txt1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.2.1 단면도

Path: /api/typ06/cgi-bin/url/nph-
um_grib_xz_txt1
파라미터: group, nwp, data, varn, lvl_lst, map, tmfc, hf, lon1, lat1, lon2,
lat2, disp"""
        return (await self.call_endpoint('um_grib_xz_txt1', params, use_sample=use_sample))

    async def um_grib_pt_txt1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.3.1 임의 격자점의 자료

Path: /api/typ06/cgi-bin/url/nph-
um_grib_pt_txt1
파라미터: group, nwp, data, varn, tmfc, hf, X, Y, disp, help"""
        return (await self.call_endpoint('um_grib_pt_txt1', params, use_sample=use_sample))

    async def um_grib_pt_txt1_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.3.2 임의 고도, 임의 격자점의 자료

Path: /api/typ06/cgi-
bin/url/nph-um_grib_pt_txt1
파라미터: group, nwp, data, varn, tmfc, hf, level, X, Y, disp,
help"""
        return (await self.call_endpoint('um_grib_pt_txt1_2', params, use_sample=use_sample))

    async def um_grib_pt_txt1_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.3.3 임의 위경도의 자료

Path: /api/typ06/cgi-bin/url/nph-
um_grib_pt_txt1
파라미터: group, nwp, data, varn, tmfc, hf, lon, lat, disp, help"""
        return (await self.call_endpoint('um_grib_pt_txt1_3', params, use_sample=use_sample))

    async def um_grib_pt_tmfc(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.4 임의 격자점의 시계열자료(발표시간 기준)

Path:
/api/typ06/url/um_grib_pt_tmfc.php
파라미터: group, nwp, data, varn, tmfc, ef, X, Y, level,
help"""
        return (await self.call_endpoint('um_grib_pt_tmfc', params, use_sample=use_sample))

    async def um_grib_pt_tmef(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.5 임의 격자점의 시계열자료(발효시간 기준)

Path:
/api/typ06/url/um_grib_pt_tmef.php
파라미터: group, nwp, data, varn, tmef, lon, lat, level,
help"""
        return (await self.call_endpoint('um_grib_pt_tmef', params, use_sample=use_sample))

    async def nwp_grib_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 통합모델(UM) 자료 조회 (~2026.3.31.) / 9.6 해당 고도,변수의 GRIB파일 다운로드

Path:
/api/typ06/url/nwp_grib_down.php
파라미터: group, nwp, data, varn, level, tmfc, hf"""
        return (await self.call_endpoint('nwp_grib_down', params, use_sample=use_sample))

    async def nwp_model_info_service_get_ldaps_unis_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. 통합모델(UM) 지역·국지예보모델(한반도·행정구역) 조회 (~2026.3.31.) / 10.1 국지예보모델단일면한반도조회

Path:
/api/typ02/openApi/NwpModelInfoService/getLdapsUnisAll
파라미터: pageNo, numOfRows,
dataType, baseTime, leadHour, dataTypeCd"""
        return (await self.call_endpoint('nwp_model_info_service_get_ldaps_unis_all', params, use_sample=use_sample))

    async def nwp_model_info_service_get_ldaps_unis_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. 통합모델(UM) 지역·국지예보모델(한반도·행정구역) 조회 (~2026.3.31.) / 10.2 국지예보모델단일면행정구역조회

Path:
/api/typ02/openApi/NwpModelInfoService/getLdapsUnisArea
파라미터: pageNo, numOfRows,
dataType, baseTime, dongCode, dataTypeCd"""
        return (await self.call_endpoint('nwp_model_info_service_get_ldaps_unis_area', params, use_sample=use_sample))

    async def nwp_model_info_service_get_rdaps_unis_all(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. 통합모델(UM) 지역·국지예보모델(한반도·행정구역) 조회 (~2026.3.31.) / 10.3 지역예보모델단일면한반도조회

Path:
/api/typ02/openApi/NwpModelInfoService/getRdapsUnisAll
파라미터: pageNo, numOfRows,
dataType, baseTime, leadHour, dataTypeCd, dongCode"""
        return (await self.call_endpoint('nwp_model_info_service_get_rdaps_unis_all', params, use_sample=use_sample))

    async def nwp_model_info_service_get_rdaps_unis_area(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. 통합모델(UM) 지역·국지예보모델(한반도·행정구역) 조회 (~2026.3.31.) / 10.4 지역예보모델단일면행정구역조회

Path:
/api/typ02/openApi/NwpModelInfoService/getRdapsUnisArea
파라미터: pageNo, numOfRows,
dataType, baseTime, dongCode, dataTypeCd"""
        return (await self.call_endpoint('nwp_model_info_service_get_rdaps_unis_area', params, use_sample=use_sample))

    async def dfs_nph_qpf_ana_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. (그래픽) 초단기강수예측 조회

Path: /api/typ03/cgi/dfs/nph-qpf_ana_img
파라미터: eva, tm, qpf, ef,
map, grid, legend, size, zoom_level, zoom_x, zoom_y, stn, x1, y1"""
        return (await self.call_endpoint('dfs_nph_qpf_ana_img', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_recreate_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. (그래픽) 분석일기도 조회 / 1.1 분석일기도

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retRecreateImgUrl.kfrm
파라미터: analTime, isTyp,
imageType, groupName, meta"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_recreate_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_composite2_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. (그래픽) 지상 해면기압, 누적강수량 예상일기도 조회(UM) / 2.1 지상 해면기압, 누적강수량 예상일기도

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retComposite2ImgUrl.kfrm
파라미터: analTime, foreTime"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_composite2_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_composite1_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. (그래픽) 500hPa 고도, 기온, 상대와도 예상일기도 조회(UM) / 3.1 500hPa 고도, 기온, 상대와도 예상일기도

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retComposite1ImgUrl.kfrm
파라미터: analTime, foreTime"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_composite1_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_model_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 수치예보모델일기도 조회 / 4.1 수치모델일기도

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retModelImgUrl.kfrm
파라미터: modl, varGrp, var, lev,
analTime, foreTime, PROJ, mapRange, ZOOMLVL, stLon, stLat, edLon, edLat, basicSmtLvl,
basicTotSmtLvl, repDispCd, symblDispType, isRasterFillCheck, meta, symbl"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_model_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_fore_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. (그래픽) 수치예보모델일기도 조회 / 4.2 불안정도, 전선 등 조회

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retForeImgUrl.kfrm
파라미터: varGrp, var, modl, lev,
analTime, foreTime, PROJ, ZOOMLVL, stLon, stLat, edLon, edLat, basicSmtLvl,
basicTotSmtLvl, repDispCd, symblDispType, isRasterFillCheck"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_fore_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_ens_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. (그래픽) 수치예보모델 앙상블일기도 조회 / 5.1 수치모델 앙상블일기도

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retEnsImgUrl.kfrm
파라미터: modl, ensType, varGrp,
var, mem, lev, analTime, foreTime, PROJ, ZOOMLVL, stLon, stLat, edLon, edLat,
basicTotSmtLvl, repDispCd, symblDispType, isRasterFillCheck, meta, symbl"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_ens_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_ocean_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. (그래픽) 파랑·폭풍해일모델일기도 조회 / 6.1 파랑·폭풍해일모델일기도

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retOceanImgUrl.kfrm
파라미터: modlGrp, modl, var,
mem, lev, analTime, foreTime, PROJ, ZOOMLVL, stLon, stLat, edLon, edLat, basicTotSmtLvl,
repDispCd, symblDispType, isRasterFillCheck, meta, symbl"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_ocean_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_crss_sctn_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. (그래픽) 연직단면도 조회 / 7.1 연직단면도

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retCrssSctnImgUrl.kfrm
파라미터: modelCd, variable,
isFill3, analTime, foreTime, locationLon01, locationLat01, locationLon02, locationLat02,
minPresAlt, maxPresAlt, log, width, height, layerInfo"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_crss_sctn_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_back_map_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. (그래픽) 지도, 경위도선, 관측자료 조회 / 8.1 지도

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retBackMapUrl.kfrm
파라미터: type, projection,
ZOOMLVL, stLon, stLat, edLon, edLat, meta"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_back_map_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_obs_img_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. (그래픽) 지도, 경위도선, 관측자료 조회 / 8.3.1 레이더 합성영상

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retObsImgUrl.kfrm
파라미터: obs, varGrp, var, lev,
analTime, PROJ, ZOOMLVL, stLon, stLat, edLon, edLat, basicSmtLvl, basicTotSmtLvl,
repDispCd, symblDispType, meta"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_obs_img_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_mdl_sample_data_url(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. (그래픽) 지도, 경위도선, 관측자료 조회 / 8.4 지점 추출

Path:
/api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retMdlSampleDataUrl.kfrm
파라미터: menuGrpCd, menu01,
menu02, menu03, varListCd, vrtcLayrCd, analTime, foreTime, basicSmtLvl, location,
project, meta"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_mdl_sample_data_url', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_model_img_url_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """그래픽 API 활용 예제 예제

Path: /api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retModelImgUrl.kfrm
파라미터:
modl, varGrp, var, lev, analTime, foreTime, PROJ, ZOOMLVL, stLon, stLat, edLon, edLat,
basicSmtLvl, basicTotSmtLvl, repDispCd, symblDispType, isRasterFillCheck, meta, symbl"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_model_img_url_2', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_back_map_url_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """그래픽 API 활용 예제 예제

Path: /api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retBackMapUrl.kfrm
파라미터:
type, projection, ZOOMLVL, stLon, stLat, edLon, edLat, meta, mdl, basicSmtLvl"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_back_map_url_2', params, use_sample=use_sample))

    async def api_iwa_img_url_api_ret_grid_img(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """그래픽 API 활용 예제 예제

Path: /api/typ07/afsiwa/iwa/api/iwaImgUrlApi/retGridImg.kfrm
파라미터:
PROJ, ZOOMLVL, stLon, stLat, edLon, edLat, contourLineColor, contourLineDiv,
contourLineThck, meta, mdl, basicSmtLvl"""
        return (await self.call_endpoint('api_iwa_img_url_api_ret_grid_img', params, use_sample=use_sample))

    async def wthr_chart_info_service_get_auxillary_chart(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 보조일기도 조회 / 1.1 보조일기도

Path: /api/typ02/openApi/WthrChartInfoService/getAuxillaryChart
파라미터: pageNo, numOfRows, dataType, code1, code2, time"""
        return (await self.call_endpoint('wthr_chart_info_service_get_auxillary_chart', params, use_sample=use_sample))

    async def wthr_chart_info_service_get_surface_chart(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 지상일기도 조회 / 2.1 지상일기도

Path: /api/typ02/openApi/WthrChartInfoService/getSurfaceChart
파라미터: pageNo, numOfRows, dataType, code, time"""
        return (await self.call_endpoint('wthr_chart_info_service_get_surface_chart', params, use_sample=use_sample))

    async def fct_shrt_reg(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 단기예보자료(2001년 2월 이후) 조회 / 1.1 단기 예보구역

Path: /api/typ01/url/fct_shrt_reg.php
파라미터:
tmfc"""
        return (await self.call_endpoint('fct_shrt_reg', params, use_sample=use_sample))

    async def fct_afs_ds(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 단기예보자료(2001년 2월 이후) 조회 / 1.2 단기 개황, disp=1(JSON)

Path: /api/typ01/url/fct_afs_ds.php
파라미터: stn, tmfc1, tmfc2, disp, help"""
        return (await self.call_endpoint('fct_afs_ds', params, use_sample=use_sample))

    async def fct_afs_dl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 단기예보자료(2001년 2월 이후) 조회 / 1.3 단기 육상예보

Path: /api/typ01/url/fct_afs_dl.php
파라미터: reg,
tmfc1, tmfc2, disp, help"""
        return (await self.call_endpoint('fct_afs_dl', params, use_sample=use_sample))

    async def fct_afs_dl2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 단기예보자료(2001년 2월 이후) 조회

Path: /api/typ01/url/fct_afs_dl2.php
파라미터: reg, tmfc1, tmfc2,
disp, help"""
        return (await self.call_endpoint('fct_afs_dl2', params, use_sample=use_sample))

    async def fct_afs_do(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 단기예보자료(2001년 2월 이후) 조회 / 1.5 단기 해상예보

Path: /api/typ01/url/fct_afs_do.php
파라미터: reg,
tmfc1, tmfc2, disp, help"""
        return (await self.call_endpoint('fct_afs_do', params, use_sample=use_sample))

    async def dfs_shrt_grd(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.1 단기예보

Path: /api/typ01/cgi-bin/url/nph-dfs_shrt_grd
파라미터: tmfc, tmef, vars"""
        return (await self.call_endpoint('dfs_shrt_grd', params, use_sample=use_sample))

    async def dfs_vsrt_grd(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.2 초단기예보

Path: /api/typ01/cgi-bin/url/nph-dfs_vsrt_grd
파라미터: tmfc, tmef, vars"""
        return (await self.call_endpoint('dfs_vsrt_grd', params, use_sample=use_sample))

    async def dfs_odam_grd(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.3 실황

Path: /api/typ01/cgi-bin/url/nph-dfs_odam_grd
파라미터: tmfc, vars"""
        return (await self.call_endpoint('dfs_odam_grd', params, use_sample=use_sample))

    async def dfs_xy_lonlat(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.4.1 동네예보 격자 번호 → 위·경도 변환

Path: /api/typ01/cgi-
bin/url/nph-dfs_xy_lonlat
파라미터: x, y, help"""
        return (await self.call_endpoint('dfs_xy_lonlat', params, use_sample=use_sample))

    async def dfs_xy_lonlat_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 동네예보(단기예보, 초단기예보, 실황) 격자자료 / 2.4.2 임의 위·경도 → 인근 동네예보 격자 번호 변환

Path: /api/typ01/cgi-
bin/url/nph-dfs_xy_lonlat
파라미터: lon, lat, help"""
        return (await self.call_endpoint('dfs_xy_lonlat_2', params, use_sample=use_sample))

    async def vilage_fcst_msg_service_get_wthr_situation(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 동네예보 통보문 조회 / 3.1 기상개황조회

Path:
/api/typ02/openApi/VilageFcstMsgService/getWthrSituation
파라미터: pageNo, numOfRows,
dataType, stnId"""
        return (await self.call_endpoint('vilage_fcst_msg_service_get_wthr_situation', params, use_sample=use_sample))

    async def vilage_fcst_msg_service_get_land_fcst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 동네예보 통보문 조회 / 3.2 육상예보조회

Path: /api/typ02/openApi/VilageFcstMsgService/getLandFcst
파라미터: pageNo, numOfRows, dataType, regId"""
        return (await self.call_endpoint('vilage_fcst_msg_service_get_land_fcst', params, use_sample=use_sample))

    async def vilage_fcst_msg_service_get_land_fcst_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 동네예보 통보문 조회 / 3.2 육상예보조회

Path: /api/typ02/openApi/VilageFcstMsgService/getLandFcst
파라미터: pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('vilage_fcst_msg_service_get_land_fcst_2', params, use_sample=use_sample))

    async def vilage_fcst_msg_service_get_sea_fcst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 동네예보 통보문 조회 / 3.3 해상예보조회

Path: /api/typ02/openApi/VilageFcstMsgService/getSeaFcst
파라미터: pageNo, numOfRows, dataType, regId"""
        return (await self.call_endpoint('vilage_fcst_msg_service_get_sea_fcst', params, use_sample=use_sample))

    async def vilage_fcst_msg_service_get_sea_fcst_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 동네예보 통보문 조회 / 3.3 해상예보조회

Path: /api/typ02/openApi/VilageFcstMsgService/getSeaFcst
파라미터: pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('vilage_fcst_msg_service_get_sea_fcst_2', params, use_sample=use_sample))

    async def vilage_fcst_info_service_2_0_get_ultra_srt_ncst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 동네예보(초단기실황·초단기예보·단기예보) 조회 / 4.1 초단기실황조회

Path:
/api/typ02/openApi/VilageFcstInfoService_2.0/getUltraSrtNcst
파라미터: pageNo, numOfRows,
dataType, base_date, base_time, nx, ny"""
        return (await self.call_endpoint('vilage_fcst_info_service_2_0_get_ultra_srt_ncst', params, use_sample=use_sample))

    async def vilage_fcst_info_service_2_0_get_ultra_srt_fcst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 동네예보(초단기실황·초단기예보·단기예보) 조회 / 4.2 초단기예보조회

Path:
/api/typ02/openApi/VilageFcstInfoService_2.0/getUltraSrtFcst
파라미터: pageNo, numOfRows,
dataType, base_date, base_time, nx, ny"""
        return (await self.call_endpoint('vilage_fcst_info_service_2_0_get_ultra_srt_fcst', params, use_sample=use_sample))

    async def vilage_fcst_info_service_2_0_get_vilage_fcst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 동네예보(초단기실황·초단기예보·단기예보) 조회 / 4.3 단기예보조회

Path:
/api/typ02/openApi/VilageFcstInfoService_2.0/getVilageFcst
파라미터: pageNo, numOfRows,
dataType, base_date, base_time, nx, ny"""
        return (await self.call_endpoint('vilage_fcst_info_service_2_0_get_vilage_fcst', params, use_sample=use_sample))

    async def vilage_fcst_info_service_2_0_get_fcst_version(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 동네예보(초단기실황·초단기예보·단기예보) 조회 / 4.4 예보버전조회

Path:
/api/typ02/openApi/VilageFcstInfoService_2.0/getFcstVersion
파라미터: pageNo, numOfRows,
dataType, ftype, basedatetime"""
        return (await self.call_endpoint('vilage_fcst_info_service_2_0_get_fcst_version', params, use_sample=use_sample))

    async def dfs_nph_dfs_shrt_ana_5d_test(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. (그래픽) 동네예보 분포도

Path: /api/typ03/cgi/dfs/nph-dfs_shrt_ana_5d_test
파라미터: data0, data1,
tm_ef, tm_fc, dtm, map, mask, color, size, effect, overlay, zoom_rate, zoom_level,
zoom_x, zoom_y, auto_man, mode, interval, rand"""
        return (await self.call_endpoint('dfs_nph_dfs_shrt_ana_5d_test', params, use_sample=use_sample))

    async def dfs_nph_dfs_vsrt_ana2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. (그래픽) 초단기예보 분포도

Path: /api/typ03/cgi/dfs/nph-dfs_vsrt_ana2
파라미터: data0, tm_fc,
data1, tm_ef, dtm, map, mask, color, size, effect, overlay, zoom_rate, zoom_level,
zoom_x, zoom_y, auto_man, mode, rand"""
        return (await self.call_endpoint('dfs_nph_dfs_vsrt_ana2', params, use_sample=use_sample))

    async def dfs_latlon_api(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 동네예보 격자데이터 위경도 조회 / 7.1 동네예보 격자데이터 위경도 조회

Path: /api/typ01/cgi-bin/url/nph-
dfs_latlon_api
파라미터: fct, latlon, disp"""
        return (await self.call_endpoint('dfs_latlon_api', params, use_sample=use_sample))

    async def dfs_latlon_file_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. 동네예보 격자데이터 위경도 조회 / 7.2 동네예보 격자데이터 위경도 파일(NetCDF) 다운로드

Path:
/api/typ01/url/dfs_latlon_file_down.php
파라미터: fct"""
        return (await self.call_endpoint('dfs_latlon_file_down', params, use_sample=use_sample))

    async def fct_medm_reg(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 중기예보자료(2001년 2월 이후) 조회 / 1.1 중기 예보구역

Path: /api/typ01/url/fct_medm_reg.php
파라미터:
tmfc"""
        return (await self.call_endpoint('fct_medm_reg', params, use_sample=use_sample))

    async def fct_afs_ws(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 중기예보자료(2001년 2월 이후) 조회 / 1.2 중기 개황, disp=1(JSON)

Path: /api/typ01/url/fct_afs_ws.php
파라미터: stn, tmfc1, tmfc2, disp, help"""
        return (await self.call_endpoint('fct_afs_ws', params, use_sample=use_sample))

    async def fct_afs_wl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 중기예보자료(2001년 2월 이후) 조회 / 1.3 중기 육상예보

Path: /api/typ01/url/fct_afs_wl.php
파라미터: reg,
tmfc1, tmfc2, tmef1, tmef2, disp, help"""
        return (await self.call_endpoint('fct_afs_wl', params, use_sample=use_sample))

    async def fct_afs_wc(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 중기예보자료(2001년 2월 이후) 조회 / 1.4 중기 기온예보

Path: /api/typ01/url/fct_afs_wc.php
파라미터: reg,
tmfc1, tmfc2, tmef1, tmef2, disp, help"""
        return (await self.call_endpoint('fct_afs_wc', params, use_sample=use_sample))

    async def fct_afs_wo(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 중기예보자료(2001년 2월 이후) 조회 / 1.5 중기 해상예보

Path: /api/typ01/url/fct_afs_wo.php
파라미터: reg,
tmfc1, tmfc2, tmef1, tmef2, disp, help"""
        return (await self.call_endpoint('fct_afs_wo', params, use_sample=use_sample))

    async def mid_fcst_info_service_get_mid_sea_fcst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 중기예보 조회 / 2.1 중기해상예보조회

Path: /api/typ02/openApi/MidFcstInfoService/getMidSeaFcst
파라미터: pageNo, numOfRows, dataType, regId, tmFc"""
        return (await self.call_endpoint('mid_fcst_info_service_get_mid_sea_fcst', params, use_sample=use_sample))

    async def mid_fcst_info_service_get_mid_sea_fcst_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 중기예보 조회 / 2.1 중기해상예보조회

Path: /api/typ02/openApi/MidFcstInfoService/getMidSeaFcst
파라미터: pageNo, numOfRows, dataType, tmFc"""
        return (await self.call_endpoint('mid_fcst_info_service_get_mid_sea_fcst_2', params, use_sample=use_sample))

    async def mid_fcst_info_service_get_mid_ta(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 중기예보 조회 / 2.2 중기기온조회

Path: /api/typ02/openApi/MidFcstInfoService/getMidTa
파라미터:
pageNo, numOfRows, dataType, regId, tmFc"""
        return (await self.call_endpoint('mid_fcst_info_service_get_mid_ta', params, use_sample=use_sample))

    async def mid_fcst_info_service_get_mid_ta_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 중기예보 조회 / 2.2 중기기온조회

Path: /api/typ02/openApi/MidFcstInfoService/getMidTa
파라미터:
pageNo, numOfRows, dataType, tmFc"""
        return (await self.call_endpoint('mid_fcst_info_service_get_mid_ta_2', params, use_sample=use_sample))

    async def mid_fcst_info_service_get_mid_land_fcst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 중기예보 조회 / 2.3 중기육상예보조회

Path: /api/typ02/openApi/MidFcstInfoService/getMidLandFcst
파라미터: pageNo, numOfRows, dataType, regId, tmFc"""
        return (await self.call_endpoint('mid_fcst_info_service_get_mid_land_fcst', params, use_sample=use_sample))

    async def mid_fcst_info_service_get_mid_land_fcst_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 중기예보 조회 / 2.3 중기육상예보조회

Path: /api/typ02/openApi/MidFcstInfoService/getMidLandFcst
파라미터: pageNo, numOfRows, dataType, tmFc"""
        return (await self.call_endpoint('mid_fcst_info_service_get_mid_land_fcst_2', params, use_sample=use_sample))

    async def mid_fcst_info_service_get_mid_fcst(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 중기예보 조회 / 2.4 중기전망조회

Path: /api/typ02/openApi/MidFcstInfoService/getMidFcst
파라미터:
pageNo, numOfRows, dataType, stnId, tmFc"""
        return (await self.call_endpoint('mid_fcst_info_service_get_mid_fcst', params, use_sample=use_sample))

    async def wrn_reg(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 특.정보 자료 조회 / 1.1 특보구역

Path: /api/typ01/url/wrn_reg.php
파라미터: tmfc"""
        return (await self.call_endpoint('wrn_reg', params, use_sample=use_sample))

    async def wrn_met_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 특.정보 자료 조회 / 1.2 특보자료

Path: /api/typ01/url/wrn_met_data.php
파라미터: reg, wrn, tmfc1,
tmfc2, disp, help"""
        return (await self.call_endpoint('wrn_met_data', params, use_sample=use_sample))

    async def wrn_inf_rpt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 특.정보 자료 조회 / 1.3 기상정보

Path: /api/typ01/url/wrn_inf_rpt.php
파라미터: tmfc1, tmfc2, stn,
disp, help"""
        return (await self.call_endpoint('wrn_inf_rpt', params, use_sample=use_sample))

    async def wthr_cmt_rpt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 특.정보 자료 조회 / 1.4 날씨해설

Path: /api/typ01/url/wthr_cmt_rpt.php
파라미터: tmfc1, tmfc2, stn,
subcd, disp, help"""
        return (await self.call_endpoint('wthr_cmt_rpt', params, use_sample=use_sample))

    async def wrn_now_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 특보현황 조회

Path: /api/typ01/url/wrn_now_data.php
파라미터: fe, tm, disp, help"""
        return (await self.call_endpoint('wrn_now_data', params, use_sample=use_sample))

    async def wrn_now_data_new(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 특보현황 조회

Path: /api/typ01/url/wrn_now_data_new.php
파라미터: fe, tm, disp, help"""
        return (await self.call_endpoint('wrn_now_data_new', params, use_sample=use_sample))

    async def wrn_nph_wrn7(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 특보 발표/발효 현황 이미지 조회 / 3.1 임의지역 특보이미지

Path: /api/typ03/cgi/wrn/nph-wrn7
파라미터: out,
tmef, city, name, tm, lon, lat, range, size, wrn"""
        return (await self.call_endpoint('wrn_nph_wrn7', params, use_sample=use_sample))

    async def ifs_fct_pstt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 영향예보 발표 현황(발표구역별 위험수준) 조회 / 1.1.1 폭염영향예보 기간 조회(발효시각 기준)

Path:
/api/typ01/url/ifs_fct_pstt.php
파라미터: tmef1, tmef2, ifpar, help"""
        return (await self.call_endpoint('ifs_fct_pstt', params, use_sample=use_sample))

    async def ifs_fct_pstt_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 영향예보 발표 현황(발표구역별 위험수준) 조회 / 1.1.2 한파영향예보 기간 조회(발표시각 기준)

Path:
/api/typ01/url/ifs_fct_pstt.php
파라미터: tmfc1, tmfc2, ifpar, help"""
        return (await self.call_endpoint('ifs_fct_pstt_2', params, use_sample=use_sample))

    async def ifs_fct_pstt_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 영향예보 발표 현황(발표구역별 위험수준) 조회 / 1.1.3 기간, 특보구역 조회(발효시각 기준)

Path:
/api/typ01/url/ifs_fct_pstt.php
파라미터: tmef1, tmef2, ifarea, regid, help"""
        return (await self.call_endpoint('ifs_fct_pstt_3', params, use_sample=use_sample))

    async def ifs_ilvl_zone_cnt(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 영향예보 위험수준별 발표지역 수 조회 / 2.1.1 기간 설정

Path: /api/typ01/url/ifs_ilvl_zone_cnt.php
파라미터:
help, tmfc1, tmfc2"""
        return (await self.call_endpoint('ifs_ilvl_zone_cnt', params, use_sample=use_sample))

    async def ifs_ilvl_zone_cnt_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 영향예보 위험수준별 발표지역 수 조회 / 2.1.2 기준일 설정

Path: /api/typ01/url/ifs_ilvl_zone_cnt.php
파라미터:
help, tmef1, tmef2"""
        return (await self.call_endpoint('ifs_ilvl_zone_cnt_2', params, use_sample=use_sample))

    async def ifs_ilvl_zone_cnt_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 영향예보 위험수준별 발표지역 수 조회 / 2.1.3 기준일, 영향분야, 관서코드 설정

Path:
/api/typ01/url/ifs_ilvl_zone_cnt.php
파라미터: help, tmef1, tmef2, ifarea, stn"""
        return (await self.call_endpoint('ifs_ilvl_zone_cnt_3', params, use_sample=use_sample))

    async def ifs_ilvl_zone_cnt_4(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 영향예보 위험수준별 발표지역 수 조회 / 2.1.4 기준일, 위험수준 설정

Path: /api/typ01/url/ifs_ilvl_zone_cnt.php
파라미터: help, tmef1, tmef2, ilvl"""
        return (await self.call_endpoint('ifs_ilvl_zone_cnt_4', params, use_sample=use_sample))

    async def ifs_ilvl_dmap(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 영향예보 위험수준 분포도 / 3.1.1 일 설정

Path: /api/typ01/url/ifs_ilvl_dmap.php
파라미터: tmfc"""
        return (await self.call_endpoint('ifs_ilvl_dmap', params, use_sample=use_sample))

    async def ifs_ilvl_dmap_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 영향예보 위험수준 분포도 / 3.1.2 일, 관서코드 설정

Path: /api/typ01/url/ifs_ilvl_dmap.php
파라미터: tmfc,
stn"""
        return (await self.call_endpoint('ifs_ilvl_dmap_2', params, use_sample=use_sample))

    async def ifs_ilvl_dmap_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 영향예보 위험수준 분포도 / 3.1.3 일, 영향예보요소 설정

Path: /api/typ01/url/ifs_ilvl_dmap.php
파라미터:
tmfc, ifpar"""
        return (await self.call_endpoint('ifs_ilvl_dmap_3', params, use_sample=use_sample))

    async def ifs_ilvl_dmap_4(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 영향예보 위험수준 분포도 / 3.1.4 일, 영향분야 설정

Path: /api/typ01/url/ifs_ilvl_dmap.php
파라미터: tmfc,
ifarea"""
        return (await self.call_endpoint('ifs_ilvl_dmap_4', params, use_sample=use_sample))

    async def fcst_zone_info_service_get_fcst_zone_cd(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 예보구역정보 조회서비스 / 1.1 예보구역코드조회

Path:
/api/typ02/openApi/FcstZoneInfoService/getFcstZoneCd
파라미터: pageNo, numOfRows, dataType,
regId"""
        return (await self.call_endpoint('fcst_zone_info_service_get_fcst_zone_cd', params, use_sample=use_sample))

    async def fcst_zone_info_service_get_fcst_zone_cd_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 예보구역정보 조회서비스 / 1.1 예보구역코드조회

Path:
/api/typ02/openApi/FcstZoneInfoService/getFcstZoneCd
파라미터: pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('fcst_zone_info_service_get_fcst_zone_cd_2', params, use_sample=use_sample))

    async def wethr_basic_info_service_get_wrn_zone_cd(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 특보구역 조회 / 2.1 특보구역코드조회

Path: /api/typ02/openApi/WethrBasicInfoService/getWrnZoneCd
파라미터: pageNo, numOfRows, dataType, korName"""
        return (await self.call_endpoint('wethr_basic_info_service_get_wrn_zone_cd', params, use_sample=use_sample))

    async def wrn_reg_aws(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. AWS 속한 특보구역 코드 조회 / 3.1 AWS가 속한 특보구역 코드

Path: /api/typ01/url/wrn_reg_aws.php
파라미터:
tm, disp, help"""
        return (await self.call_endpoint('wrn_reg_aws', params, use_sample=use_sample))

    async def wrn_reg_aws2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. AWS 속한 특보구역 코드 조회 / 3.2 AWS가 속한 특보구역 코드(특보구역명 포함)

Path:
/api/typ01/url/wrn_reg_aws2.php
파라미터: tm, disp, help"""
        return (await self.call_endpoint('wrn_reg_aws2', params, use_sample=use_sample))

    async def gts_syn1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. GTS 지상(SYNOP) 조회 / 1.1 GTS 지상관측 조회(TAC)

Path: /api/typ01/url/gts_syn1.php
파라미터: tm,
dtm, stn, help"""
        return (await self.call_endpoint('gts_syn1', params, use_sample=use_sample))

    async def gts_bufr_syn1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. GTS 지상(SYNOP) 조회 / 1.2 GTS 지상관측 조회(BUFR자료를 TAC 형태로 변환)

Path:
/api/typ01/url/gts_bufr_syn1.php
파라미터: tm, dtm, stn, help"""
        return (await self.call_endpoint('gts_bufr_syn1', params, use_sample=use_sample))

    async def gts_bufr_syn(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. GTS 지상(SYNOP) 조회 / 1.3 GTS 지상관측 조회(BUFR)

Path: /api/typ01/url/gts_bufr_syn.php
파라미터:
tm, dtm, stn, help"""
        return (await self.call_endpoint('gts_bufr_syn', params, use_sample=use_sample))

    async def gts_syn(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. GTS 지상(SYNOP) 조회 / 1.4 TAC+BUFR (TAC포맷)

Path: /api/typ01/url/gts_syn.php
파라미터: tm,
dtm, stn, help"""
        return (await self.call_endpoint('gts_syn', params, use_sample=use_sample))

    async def gts_ship1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. GTS 선박(SHIP) 조회 / 2.1 TAC

Path: /api/typ01/url/gts_ship1.php
파라미터: tm, dtm, help"""
        return (await self.call_endpoint('gts_ship1', params, use_sample=use_sample))

    async def gts_bufr_ship(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. GTS 선박(SHIP) 조회 / 2.2 BUFR

Path: /api/typ01/url/gts_bufr_ship.php
파라미터: tm, dtm,
help"""
        return (await self.call_endpoint('gts_bufr_ship', params, use_sample=use_sample))

    async def gts_ship(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. GTS 선박(SHIP) 조회 / 2.3 TAC+BUFR:TAC포맷

Path: /api/typ01/url/gts_ship.php
파라미터: tm,
dtm, help"""
        return (await self.call_endpoint('gts_ship', params, use_sample=use_sample))

    async def gts_buoy1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. GTS 부이(BUOY) 조회

Path: /api/typ01/url/gts_buoy1.php
파라미터: tm, dtm, stn, help"""
        return (await self.call_endpoint('gts_buoy1', params, use_sample=use_sample))

    async def gts_buoy2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. GTS 부이(BUOY) 조회 / 3.2 TAC

Path: /api/typ01/url/gts_buoy2.php
파라미터: tm, dtm, stn,
help"""
        return (await self.call_endpoint('gts_buoy2', params, use_sample=use_sample))

    async def gts_bufr_buoy(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. GTS 부이(BUOY) 조회 / 3.3 BUFR

Path: /api/typ01/url/gts_bufr_buoy.php
파라미터: tm, dtm,
stn, help"""
        return (await self.call_endpoint('gts_bufr_buoy', params, use_sample=use_sample))

    async def gts_buoy(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. GTS 부이(BUOY) 조회 / 3.4 TAC+BUFR

Path: /api/typ01/url/gts_buoy.php
파라미터: tm, dtm, stn,
help"""
        return (await self.call_endpoint('gts_buoy', params, use_sample=use_sample))

    async def gts_temp1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. GTS 고층(TEMP) 조회 / 4.1 TAC

Path: /api/typ01/url/gts_temp1.php
파라미터: tm, stn, pa, help"""
        return (await self.call_endpoint('gts_temp1', params, use_sample=use_sample))

    async def gts_bufr_temp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. GTS 고층(TEMP) 조회 / 4.2 BUFR

Path: /api/typ01/url/gts_bufr_temp.php
파라미터: tm, stn, pa,
help"""
        return (await self.call_endpoint('gts_bufr_temp', params, use_sample=use_sample))

    async def gts_temp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. GTS 고층(TEMP) 조회 / 4.3 TAC+BUFR

Path: /api/typ01/url/gts_temp.php
파라미터: tm, stn, pa,
help"""
        return (await self.call_endpoint('gts_temp', params, use_sample=use_sample))

    async def gts_pilot(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. GTS 고층(TEMP) 조회

Path: /api/typ01/url/gts_pilot.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('gts_pilot', params, use_sample=use_sample))

    async def gts_airep1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. GTS AIREP 조회

Path: /api/typ01/url/gts_airep1.php
파라미터: tm, dtm, stn, help"""
        return (await self.call_endpoint('gts_airep1', params, use_sample=use_sample))

    async def gts_metar_dec(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. GTS METAR 조회

Path: /api/typ01/url/gts_metar_dec.php
파라미터: tm1, tm2, help"""
        return (await self.call_endpoint('gts_metar_dec', params, use_sample=use_sample))

    async def amdar_bufr(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. GTS AMDAR(항공기관측 기상자료) 조회 / 7.1.1 전체영역

Path: /api/typ01/cgi-bin/url/nph-amdar_bufr
파라미터: flag, tm"""
        return (await self.call_endpoint('amdar_bufr', params, use_sample=use_sample))

    async def amdar_bufr_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. GTS AMDAR(항공기관측 기상자료) 조회 / 7.1.2 특정영역, 특정고도

Path: /api/typ01/cgi-bin/url/nph-
amdar_bufr
파라미터: flag, tm, lon1, lat1, lon2, lat2, mode, pa"""
        return (await self.call_endpoint('amdar_bufr_2', params, use_sample=use_sample))

    async def amdar_bufr_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. GTS AMDAR(항공기관측 기상자료) 조회 / 7.1.3 특정영역

Path: /api/typ01/cgi-bin/url/nph-amdar_bufr
파라미터: flag, tm, lon1, lat1, lon2, lat2, mode"""
        return (await self.call_endpoint('amdar_bufr_3', params, use_sample=use_sample))

    async def amdar_bufr_4(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """7. GTS AMDAR(항공기관측 기상자료) 조회 / 7.1.4 특정항공기

Path: /api/typ01/cgi-bin/url/nph-amdar_bufr
파라미터: flag, tm, aircraft, fname"""
        return (await self.call_endpoint('amdar_bufr_4', params, use_sample=use_sample))

    async def gts_cht_sfc(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 분석일기도용 GTS 지상/해상자료 조회 / 8.1 TAC기반

Path: /api/typ01/url/gts_cht_sfc.php
파라미터: tm,
help"""
        return (await self.call_endpoint('gts_cht_sfc', params, use_sample=use_sample))

    async def gts_cht_sfc_tot(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 분석일기도용 GTS 지상/해상자료 조회 / 8.2 TAC+BUFR (TAC포맷)

Path:
/api/typ01/url/gts_cht_sfc_tot.php
파라미터: tm, help"""
        return (await self.call_endpoint('gts_cht_sfc_tot', params, use_sample=use_sample))

    async def gts_cht_syn(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 분석일기도용 GTS 지상/해상자료 조회 / 8.3.1 TAC+BUFR (BUOY반영)

Path: /api/typ01/url/gts_cht_syn.php
파라미터: tm, help"""
        return (await self.call_endpoint('gts_cht_syn', params, use_sample=use_sample))

    async def gts_cht_syn_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """8. 분석일기도용 GTS 지상/해상자료 조회 / 8.3.2 TAC+BUFR (BUOY반영), 특정 영역만

Path:
/api/typ01/url/gts_cht_syn.php
파라미터: tm, lon1, lon2, lat1, lat2, help"""
        return (await self.call_endpoint('gts_cht_syn_2', params, use_sample=use_sample))

    async def gts_cht_temp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """9. 분석일기도용 GTS 고층(TEMP) 조회 / 9.1 특정 영역 자료만 추출

Path: /api/typ01/url/gts_cht_temp.php
파라미터: tm, stn, pa, lon1, lon2, lat1, lat2, help"""
        return (await self.call_endpoint('gts_cht_temp', params, use_sample=use_sample))

    async def gts_cht_pilot(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """10. 분석일기도용 GTS 고층(PILOT) 조회

Path: /api/typ01/url/gts_cht_pilot.php
파라미터: tm, stn, help"""
        return (await self.call_endpoint('gts_cht_pilot', params, use_sample=use_sample))

    async def gts_info_service_get_buoy(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. 세계기상전문(GTS)_조회서비스 / 11.1 부이(BUOY) 조회

Path:
/api/typ02/openApi/GtsInfoService/getBuoy
파라미터: numOfRows, pageNo, dataType, tm, stnId"""
        return (await self.call_endpoint('gts_info_service_get_buoy', params, use_sample=use_sample))

    async def gts_info_service_get_synop(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. 세계기상전문(GTS)_조회서비스 / 11.2 지상(SYNOP) 조회

Path:
/api/typ02/openApi/GtsInfoService/getSynop
파라미터: numOfRows, pageNo, dataType, tm, stnId"""
        return (await self.call_endpoint('gts_info_service_get_synop', params, use_sample=use_sample))

    async def gts_info_service_get_temp(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """11. 세계기상전문(GTS)_조회서비스 / 11.3 고층(TEMP) 조회

Path:
/api/typ02/openApi/GtsInfoService/getTemp
파라미터: numOfRows, pageNo, dataType, tm, stnId"""
        return (await self.call_endpoint('gts_info_service_get_temp', params, use_sample=use_sample))

    async def stn_gts1(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. GTS 지점정보 / 1.1 GTS 지점정보 조회

Path: /api/typ01/url/stn_gts1.php
파라미터: tm, ra, stn, upp,
mode"""
        return (await self.call_endpoint('stn_gts1', params, use_sample=use_sample))

    async def gts_info_service_get_gts_stn(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 세계기상전문(GTS) 국가별지점 조회서비스 / 2.1 GTS 지점조회

Path:
/api/typ02/openApi/GtsInfoService/getGtsStn
파라미터: numOfRows, pageNo, dataType, cc,
category"""
        return (await self.call_endpoint('gts_info_service_get_gts_stn', params, use_sample=use_sample))

    async def ncei_gsoh_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 전세계 지상관측(시간자료): 1901년 ~ 2022년 / 1.1.1 여러 지점

Path: /api/typ01/url/ncei_gsoh_data.php
파라미터: tm, stns"""
        return (await self.call_endpoint('ncei_gsoh_data', params, use_sample=use_sample))

    async def ncei_gsoh_data_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 전세계 지상관측(시간자료): 1901년 ~ 2022년 / 1.1.2 시간 구간

Path: /api/typ01/url/ncei_gsoh_data.php
파라미터: tm1, tm2, stns"""
        return (await self.call_endpoint('ncei_gsoh_data_2', params, use_sample=use_sample))

    async def ncei_gsoh_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 전세계 지상관측(시간자료): 1901년 ~ 2022년 / 1.2 1개 지점의 해당 연도

Path:
/api/typ01/url/ncei_gsoh_file.php
파라미터: YY, stn"""
        return (await self.call_endpoint('ncei_gsoh_file', params, use_sample=use_sample))

    async def ncei_gsoh_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 전세계 지상관측(시간자료): 1901년 ~ 2022년 / 1.3 해당 연도의 파일 목록

Path:
/api/typ01/url/ncei_gsoh_list.php
파라미터: YY"""
        return (await self.call_endpoint('ncei_gsoh_list', params, use_sample=use_sample))

    async def ncei_gsod_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.1.1 여러 지점

Path: /api/typ01/url/ncei_gsod_data.php
파라미터: tm, stns"""
        return (await self.call_endpoint('ncei_gsod_data', params, use_sample=use_sample))

    async def ncei_gsod_data_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.1.2 시간 구간

Path: /api/typ01/url/ncei_gsod_data.php
파라미터: tm1, tm2, stns"""
        return (await self.call_endpoint('ncei_gsod_data_2', params, use_sample=use_sample))

    async def ncei_gsod_data_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.1.3 임의 영역내

Path: /api/typ01/url/ncei_gsod_data.php
파라미터: tm, lon1, lon2, lat1, lat2"""
        return (await self.call_endpoint('ncei_gsod_data_3', params, use_sample=use_sample))

    async def ncei_gsod_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.2 1개 지점의 해당 연도

Path:
/api/typ01/url/ncei_gsod_file.php
파라미터: YY, stn"""
        return (await self.call_endpoint('ncei_gsod_file', params, use_sample=use_sample))

    async def ncei_gsod_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 전세계 지상관측(일통계) : 1929년~2022년 / 2.3 해당 연도의 파일 목록

Path:
/api/typ01/url/ncei_gsod_list.php
파라미터: YY"""
        return (await self.call_endpoint('ncei_gsod_list', params, use_sample=use_sample))

    async def ncei_gsom_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.1.1 여러 지점

Path: /api/typ01/url/ncei_gsom_data.php
파라미터: tm, stns"""
        return (await self.call_endpoint('ncei_gsom_data', params, use_sample=use_sample))

    async def ncei_gsom_data_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.1.2 시간 구간

Path: /api/typ01/url/ncei_gsom_data.php
파라미터: tm1, tm2, stns"""
        return (await self.call_endpoint('ncei_gsom_data_2', params, use_sample=use_sample))

    async def ncei_gsom_data_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.1.3 임의 영역내

Path: /api/typ01/url/ncei_gsom_data.php
파라미터: tm, lon1, lon2, lat1, lat2"""
        return (await self.call_endpoint('ncei_gsom_data_3', params, use_sample=use_sample))

    async def ncei_gsom_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.2 1개 지점의 전체 자료

Path:
/api/typ01/url/ncei_gsom_file.php
파라미터: stn"""
        return (await self.call_endpoint('ncei_gsom_file', params, use_sample=use_sample))

    async def ncei_gsom_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 전세계 지상관측(월통계) : 1763년~2022년 / 3.3 파일 목록

Path: /api/typ01/url/ncei_gsom_list.php
파라미터: 없음"""
        return (await self.call_endpoint('ncei_gsom_list', params, use_sample=use_sample))

    async def ncei_gsoy_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.1.1 여러 지점

Path: /api/typ01/url/ncei_gsoy_data.php
파라미터: tm, stns"""
        return (await self.call_endpoint('ncei_gsoy_data', params, use_sample=use_sample))

    async def ncei_gsoy_data_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.1.2 시간 구간

Path: /api/typ01/url/ncei_gsoy_data.php
파라미터: tm1, tm2, stns"""
        return (await self.call_endpoint('ncei_gsoy_data_2', params, use_sample=use_sample))

    async def ncei_gsoy_data_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.1.3 임의 영역내

Path: /api/typ01/url/ncei_gsoy_data.php
파라미터: tm, lon1, lon2, lat1, lat2"""
        return (await self.call_endpoint('ncei_gsoy_data_3', params, use_sample=use_sample))

    async def ncei_gsoy_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.2 1개 지점의 전체 자료

Path:
/api/typ01/url/ncei_gsoy_file.php
파라미터: stn"""
        return (await self.call_endpoint('ncei_gsoy_file', params, use_sample=use_sample))

    async def ncei_gsoy_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 전세계 지상관측(연통계) : 1763년~2022년 / 4.3 파일 목록

Path: /api/typ01/url/ncei_gsoy_list.php
파라미터: 없음"""
        return (await self.call_endpoint('ncei_gsoy_list', params, use_sample=use_sample))

    async def ncei_upp_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.1.1 여러 지점

Path: /api/typ01/url/ncei_upp_data.php
파라미터: tm, stns"""
        return (await self.call_endpoint('ncei_upp_data', params, use_sample=use_sample))

    async def ncei_upp_data_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.1.2 시간 구간

Path: /api/typ01/url/ncei_upp_data.php
파라미터: tm1, tm2, stns"""
        return (await self.call_endpoint('ncei_upp_data_2', params, use_sample=use_sample))

    async def ncei_upp_data_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.1.3 임의 영역내

Path: /api/typ01/url/ncei_upp_data.php
파라미터: tm, lon1, lon2, lat1, lat2"""
        return (await self.call_endpoint('ncei_upp_data_3', params, use_sample=use_sample))

    async def ncei_upp_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.2 1개 지점의 전체 자료

Path:
/api/typ01/url/ncei_upp_file.php
파라미터: stn"""
        return (await self.call_endpoint('ncei_upp_file', params, use_sample=use_sample))

    async def ncei_upp_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 전세계 고층관측(라디오존데) : 1905년~2022년 / 5.3 파일 목록

Path: /api/typ01/url/ncei_upp_list.php
파라미터: 없음"""
        return (await self.call_endpoint('ncei_upp_list', params, use_sample=use_sample))

    async def ncei_gsea_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.1.1 여러 지점

Path:
/api/typ01/url/ncei_gsea_data.php
파라미터: tm, stns"""
        return (await self.call_endpoint('ncei_gsea_data', params, use_sample=use_sample))

    async def ncei_gsea_data_2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.1.2 시간 구간

Path:
/api/typ01/url/ncei_gsea_data.php
파라미터: tm1, tm2, stns"""
        return (await self.call_endpoint('ncei_gsea_data_2', params, use_sample=use_sample))

    async def ncei_gsea_data_3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.1.3 임의 영역내

Path:
/api/typ01/url/ncei_gsea_data.php
파라미터: tm1, tm2, lon1, lon2, lat1, lat2"""
        return (await self.call_endpoint('ncei_gsea_data_3', params, use_sample=use_sample))

    async def ncei_gsea_file(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.2 해당 영역의 해당 년월자료

Path:
/api/typ01/url/ncei_gsea_file.php
파라미터: YM, file"""
        return (await self.call_endpoint('ncei_gsea_file', params, use_sample=use_sample))

    async def ncei_gsea_list(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """6. 전세계 해상관측(부이,선박) : 1662년10월~2023년1월 / 6.3 해당 연월의 파일 목록

Path:
/api/typ01/url/ncei_gsea_list.php
파라미터: YM"""
        return (await self.call_endpoint('ncei_gsea_list', params, use_sample=use_sample))

    async def amm_iwxxm_service_get_metar(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 항공기상전문 조회 / 1.1 METAR/SPECI조회

Path: /api/typ02/openApi/AmmIwxxmService/getMetar
파라미터: pageNo, numOfRows, dataType, icao"""
        return (await self.call_endpoint('amm_iwxxm_service_get_metar', params, use_sample=use_sample))

    async def air_metar_dec(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 기상청 METAR 해독자료 / 2.1 기상청 METAR

Path: /api/typ01/url/air_metar_dec.php
파라미터: tm, org,
help"""
        return (await self.call_endpoint('air_metar_dec', params, use_sample=use_sample))

    async def sfc_yearly_info_service_getr_air_stn_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 항공 지상기상연보 조회 / 3.1 항공기상관측지점일람표조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getrAirStnLstTbl
파라미터: pageNo, numOfRows,
dataType, year"""
        return (await self.call_endpoint('sfc_yearly_info_service_getr_air_stn_lst_tbl', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_air_stn_info(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 항공 지상기상연보 조회 / 3.2 요소별항공관측지점정보조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getAirStnInfo
파라미터: pageNo, numOfRows, dataType,
year, station"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_air_stn_info', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_air_stn_info2(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 항공 지상기상연보 조회 / 3.3 요소별항공관측지점정보(2)조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getAirStnInfo2
파라미터: pageNo, numOfRows,
dataType, year, station"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_air_stn_info2', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_air_stn_info3(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 항공 지상기상연보 조회 / 3.4 요소별항공관측지점정보(3)조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getAirStnInfo3
파라미터: pageNo, numOfRows,
dataType, year, station"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_air_stn_info3', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_sfc_stn_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 항공 지상기상연보 조회 / 3.5 지상관측지점일람표조회

Path:
/api/typ02/openApi/SfcYearlyInfoService/getSfcStnLstTbl
파라미터: pageNo, numOfRows,
dataType, year"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_sfc_stn_lst_tbl', params, use_sample=use_sample))

    async def sfc_yearly_info_service_get_note(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 항공 지상기상연보 조회 / 3.6 일러두기조회

Path: /api/typ02/openApi/SfcYearlyInfoService/getNote
파라미터: pageNo, numOfRows, dataType, year"""
        return (await self.call_endpoint('sfc_yearly_info_service_get_note', params, use_sample=use_sample))

    async def sfc_mtly_info_service_get_daily_air_data(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 항공 지상기상월보 조회 / 4.1 일별항공기상자료조회

Path:
/api/typ02/openApi/SfcMtlyInfoService/getDailyAirData
파라미터: pageNo, numOfRows, dataType,
year, month, station"""
        return (await self.call_endpoint('sfc_mtly_info_service_get_daily_air_data', params, use_sample=use_sample))

    async def sfc_mtly_info_service_getr_air_stn_lst_tbl(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 항공 지상기상월보 조회 / 4.2 항공기상관측지점일람표조회

Path:
/api/typ02/openApi/SfcMtlyInfoService/getrAirStnLstTbl
파라미터: pageNo, numOfRows,
dataType, year, month"""
        return (await self.call_endpoint('sfc_mtly_info_service_getr_air_stn_lst_tbl', params, use_sample=use_sample))

    async def sfc_mtly_info_service_get_air_note(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 항공 지상기상월보 조회 / 4.3 항공기상관측일러두기조회

Path:
/api/typ02/openApi/SfcMtlyInfoService/getAirNote
파라미터: pageNo, numOfRows, dataType,
year, month"""
        return (await self.call_endpoint('sfc_mtly_info_service_get_air_note', params, use_sample=use_sample))

    async def kma_air_tm(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """5. 항공통계자료 조회

Path: /api/typ01/url/kma_air_tm.php
파라미터: tm1, tm2, stn, help"""
        return (await self.call_endpoint('kma_air_tm', params, use_sample=use_sample))

    async def amos(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 기상청 AMOS 매분자료 조회

Path: /api/typ01/url/amos.php
파라미터: tm, dtm, stn, help"""
        return (await self.call_endpoint('amos', params, use_sample=use_sample))

    async def air_info_service_get_air_info(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 국내 공항 이륙예보 조회 / 1.1 국내 공항 이륙예보 조회

Path: /api/typ02/openApi/AirInfoService/getAirInfo
파라미터: numOfRows, pageNo, dataType, fctm, icaoCode"""
        return (await self.call_endpoint('air_info_service_get_air_info', params, use_sample=use_sample))

    async def amm_iwxxm_service_get_taf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 항공기상예·특보전문 조회 / 2.1 TAF조회

Path: /api/typ02/openApi/AmmIwxxmService/getTaf
파라미터:
pageNo, numOfRows, dataType, icao"""
        return (await self.call_endpoint('amm_iwxxm_service_get_taf', params, use_sample=use_sample))

    async def amm_iwxxm_service_get_sigmet(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 항공기상예·특보전문 조회 / 2.2 SIGMET 조회

Path: /api/typ02/openApi/AmmIwxxmService/getSigmet
파라미터: pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('amm_iwxxm_service_get_sigmet', params, use_sample=use_sample))

    async def amm_iwxxm_service_get_airmet(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 항공기상예·특보전문 조회 / 2.3 AIRMET 조회

Path: /api/typ02/openApi/AmmIwxxmService/getAirmet
파라미터: pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('amm_iwxxm_service_get_airmet', params, use_sample=use_sample))

    async def aftn_amm_service_get_metar(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 세계공항 항공기상전문 조회서비스 / 3.1 METAR/SPECI조회

Path:
/api/typ02/openApi/AftnAmmService/getMetar
파라미터: pageNo, numOfRows, dataType, icao"""
        return (await self.call_endpoint('aftn_amm_service_get_metar', params, use_sample=use_sample))

    async def aftn_amm_service_get_sigmet(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 세계공항 항공기상전문 조회서비스 / 3.2 SIGMET조회

Path: /api/typ02/openApi/AftnAmmService/getSigmet
파라미터: pageNo, numOfRows, dataType, icao"""
        return (await self.call_endpoint('aftn_amm_service_get_sigmet', params, use_sample=use_sample))

    async def aftn_amm_service_get_taf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 세계공항 항공기상전문 조회서비스 / 3.3 TAF조회

Path: /api/typ02/openApi/AftnAmmService/getTaf
파라미터:
pageNo, numOfRows, dataType, icao"""
        return (await self.call_endpoint('aftn_amm_service_get_taf', params, use_sample=use_sample))

    async def amm_service_get_taf(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 항공기상전문 조회서비스 / 4.1 TAF조회

Path: /api/typ02/openApi/AmmService/getTaf
파라미터: pageNo,
numOfRows, dataType, icao"""
        return (await self.call_endpoint('amm_service_get_taf', params, use_sample=use_sample))

    async def amm_service_get_airmet(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 항공기상전문 조회서비스 / 4.2 AIRMET조회

Path: /api/typ02/openApi/AmmService/getAirmet
파라미터:
pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('amm_service_get_airmet', params, use_sample=use_sample))

    async def amm_service_get_sigmet(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 항공기상전문 조회서비스 / 4.3 SIGMET조회

Path: /api/typ02/openApi/AmmService/getSigmet
파라미터:
pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('amm_service_get_sigmet', params, use_sample=use_sample))

    async def amm_service_get_warning(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """4. 항공기상전문 조회서비스 / 4.4 공항경보조회

Path: /api/typ02/openApi/AmmService/getWarning
파라미터:
pageNo, numOfRows, dataType"""
        return (await self.call_endpoint('amm_service_get_warning', params, use_sample=use_sample))

    async def amdar_kma(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 국내 AMDAR 자료 조회

Path: /api/typ01/url/amdar_kma.php
파라미터: tm1, tm2, st, help"""
        return (await self.call_endpoint('amdar_kma', params, use_sample=use_sample))

    async def air_port_service_get_air_port(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 국내공항 기상정보 조회 / 1.1 국내 공항기상 조회 서비스

Path: /api/typ02/openApi/AirPortService/getAirPort
파라미터: numOfRows, pageNo, dataType, base_date, base_time, airPortCd"""
        return (await self.call_endpoint('air_port_service_get_air_port', params, use_sample=use_sample))

    async def amo_sigwx(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 저고도 중요기상예보 조회서비스 / 1.1 저고도 중요기상정보(SIGWX) 조회

Path: /api/typ01/url/amo_sigwx.php
파라미터:
tmfc"""
        return (await self.call_endpoint('amo_sigwx', params, use_sample=use_sample))

    async def amo_wintem(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """2. 저고도 한반도 WINTEM(바람기온) 조회서비스 / 2.1 저고도 한반도 WINTEM(바람기온) 조회

Path:
/api/typ01/url/amo_wintem.php
파라미터: tmfc, ef, ht"""
        return (await self.call_endpoint('amo_wintem', params, use_sample=use_sample))

    async def amo_nwp_file_down(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """3. 저고도 난류예측자료 다운로드 / 3.1 저고도 난류예측자료 다운로드(NetCDF)

Path:
/api/typ01/url/amo_nwp_file_down.php
파라미터: tmfc, ef"""
        return (await self.call_endpoint('amo_nwp_file_down', params, use_sample=use_sample))

    async def lidar(
        self,
        *,
        use_sample: bool = False,
        **params: Any,
    ) -> ApiHubResponse:
        """1. 라이다(LIDAR) 고도별 수평바람장 조회서비스

Path: /api/typ01/url/lidar.php
파라미터: tm, stn, var,
altitude"""
        return (await self.call_endpoint('lidar', params, use_sample=use_sample))


__all__ = [
    "APIHUB_ATTACHMENTS",
    "APIHUB_ENDPOINTS",
    "APIHUB_ENDPOINTS_BY_NAME",
    "ApiHubGeneratedClient",
]
