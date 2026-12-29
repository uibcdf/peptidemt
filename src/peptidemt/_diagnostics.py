"""Catalog-owned operational diagnostics, separate from scientific result data."""

from smonitor.integrations import CatalogException, CatalogWarning, DiagnosticBundle

from ._private.smonitor import CATALOG, META, PACKAGE_ROOT


class AssessmentCompositionMismatchError(CatalogException, ValueError):
    catalog_key = "AssessmentCompositionMismatchError"

    def __init__(self, message=None, *, location=None):
        super().__init__(
            message, catalog=CATALOG, meta=META, extra={"location": location}
        )


class AssessmentPoolMismatchError(CatalogException, ValueError):
    catalog_key = "AssessmentPoolMismatchError"

    def __init__(
        self,
        message=None,
        *,
        source_number=None,
        token=None,
        differences=None,
        actual_count=None,
        reference_count=None,
    ):
        super().__init__(
            message,
            catalog=CATALOG,
            meta=META,
            extra={
                "source_number": source_number,
                "token": token,
                "differences": differences,
                "actual_count": actual_count,
                "reference_count": reference_count,
            },
        )


class RequiredDependencyError(CatalogException, ImportError):
    catalog_key = "RequiredDependencyError"

    def __init__(self, message=None, *, library=None, caller=None):
        super().__init__(
            message,
            catalog=CATALOG,
            meta=META,
            extra={"library": library, "caller": caller},
        )


class MacrelFailureWarning(CatalogWarning):
    catalog_key = "MacrelFailureWarning"

    def __init__(self, message=None, *, stage=None, cause_type=None):
        super().__init__(
            message,
            catalog=CATALOG,
            meta=META,
            extra={
                key: value
                for key, value in {"stage": stage, "cause_type": cause_type}.items()
                if value is not None
            },
        )


class AttributionWarning(CatalogWarning):
    catalog_key = "AttributionWarning"

    def __init__(self, message=None, *, cause_type=None):
        super().__init__(
            message,
            catalog=CATALOG,
            meta=META,
            extra={"cause_type": cause_type} if cause_type is not None else {},
        )


class AssessmentFailureWarning(MacrelFailureWarning):
    catalog_key = "AssessmentFailureWarning"


class HydrAMPFailureWarning(MacrelFailureWarning):
    catalog_key = "HydrAMPFailureWarning"


class HydrAMPAttributionWarning(AttributionWarning):
    catalog_key = "HydrAMPAttributionWarning"


bundle = DiagnosticBundle(CATALOG, META, PACKAGE_ROOT)
