"""기상청 공공 날씨 API용 Python 도구."""

from ._credentials import api_key_for_gateway, env_names_for_gateway, load_local_env
from ._ratelimit import AsyncTokenBucket
from .apihub import (
    ApiHubAttachment,
    ApiHubClient,
    ApiHubEndpoint,
    ApiHubResponse,
    ApiHubService,
)
from .apihub_endpoints import APIHUB_ATTACHMENTS, APIHUB_ENDPOINTS, ApiHubGeneratedClient
from .catalog import ApiCatalogEntry, api_catalog, apihub_endpoint_catalog
from .client import ForecastService, KmaClient
from .codes import label_for, parse_amount, unit_for
from .datagokr import DataGoKrClient
from .datagokr_catalog import KMA_DATA_GOKR_DATASETS, DataGoKrDatasetSpec
from .debug import (
    DEFAULT_ASSERTION,
    SENSITIVE_KEYS,
    DebugRun,
    debug_error,
    jsonable,
    redact_sensitive,
    save_fixture,
    slugify_case_name,
)
from .enums import (
    ForecastPrecipitationType,
    KmaEndpoint,
    ObservedPrecipitationType,
    SkyCode,
    WeatherCategory,
)
from .exceptions import (
    KmaAuthError,
    KmaError,
    KmaParseError,
    KmaRequestError,
    KmaSchemaDriftError,
    KmaSchemaDriftWarning,
    KmaServerError,
    KmaValidationError,
)
from .grid import kma_grid_to_wgs84, to_grid, to_latlon, wgs84_to_kma_grid
from .locations import GridPoint, LatLon, normalize_location
from .metadata import PaginationReceipt, ResponseMetadata, make_cache_key, sanitize_request_params
from .missing import KMA_MISSING_ABS_THRESHOLD, is_missing
from .models import (
    AsosDailyItem,
    AsosHourlyItem,
    BeachForecastItem,
    BeachSunTime,
    BeachTideItem,
    BeachWaterTemperature,
    BeachWaveHeight,
    DataGoKrItem,
    ForecastItem,
    ForecastTimepoint,
    MidForecastItem,
    WeatherSnapshot,
    WeatherWarningItem,
)
from .pagination import PaginationLimitWarning, has_next_page, iter_pages, next_page_no
from .time_utils import (
    base_available_at,
    cache_expire_at,
    latest_mid_fcst_base,
    latest_mid_fcst_time,
    mid_fcst_publish_hours,
)
from .timeline import pivot_forecast_items

__all__ = [
    "AsyncTokenBucket",
    "APIHUB_ATTACHMENTS",
    "APIHUB_ENDPOINTS",
    "ApiHubClient",
    "ApiHubAttachment",
    "ApiHubEndpoint",
    "ApiHubGeneratedClient",
    "ApiHubResponse",
    "ApiHubService",
    "ApiCatalogEntry",
    "AsosDailyItem",
    "AsosHourlyItem",
    "BeachForecastItem",
    "BeachSunTime",
    "BeachTideItem",
    "BeachWaterTemperature",
    "BeachWaveHeight",
    "DEFAULT_ASSERTION",
    "DataGoKrClient",
    "DataGoKrDatasetSpec",
    "DataGoKrItem",
    "DebugRun",
    "ForecastItem",
    "ForecastService",
    "ForecastTimepoint",
    "ForecastPrecipitationType",
    "GridPoint",
    "KmaAuthError",
    "KmaClient",
    "KmaEndpoint",
    "KmaError",
    "KmaParseError",
    "KmaSchemaDriftError",
    "KmaSchemaDriftWarning",
    "KmaRequestError",
    "KmaServerError",
    "KmaValidationError",
    "KMA_DATA_GOKR_DATASETS",
    "KMA_MISSING_ABS_THRESHOLD",
    "LatLon",
    "MidForecastItem",
    "ObservedPrecipitationType",
    "PaginationLimitWarning",
    "PaginationReceipt",
    "ResponseMetadata",
    "SENSITIVE_KEYS",
    "SkyCode",
    "WeatherCategory",
    "WeatherSnapshot",
    "WeatherWarningItem",
    "api_key_for_gateway",
    "has_next_page",
    "api_catalog",
    "apihub_endpoint_catalog",
    "debug_error",
    "is_missing",
    "iter_pages",
    "jsonable",
    "kma_grid_to_wgs84",
    "label_for",
    "base_available_at",
    "cache_expire_at",
    "latest_mid_fcst_base",
    "latest_mid_fcst_time",
    "load_local_env",
    "make_cache_key",
    "mid_fcst_publish_hours",
    "next_page_no",
    "normalize_location",
    "env_names_for_gateway",
    "parse_amount",
    "pivot_forecast_items",
    "redact_sensitive",
    "sanitize_request_params",
    "save_fixture",
    "slugify_case_name",
    "to_grid",
    "to_latlon",
    "unit_for",
    "wgs84_to_kma_grid",
]
