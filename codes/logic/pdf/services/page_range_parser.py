"""Page Range Parser - Parses page range strings into structured data."""

from typing import List, Tuple


class PageRangeParser:
    """
    Service for parsing page range strings into structured page ranges.

    This is a stub service. The actual parsing logic will be implemented later.
    """

    def parse(self, ranges_text: str, max_pages: int) -> List[Tuple[int, int]]:
        """
        Parse a page range string into a list of (start, end) tuples.

        Args:
            ranges_text: Page range string (e.g., "1-3,5,7-")
            max_pages: Maximum number of pages in the PDF (1-based)

        Returns:
            List of (start_page, end_page) tuples (0-based, inclusive)

        Raises:
            ValueError: If the range string is invalid or out of bounds

        Examples:
            "1-3" -> [(0, 2)]
            "5" -> [(4, 4)]
            "7-" -> [(6, max_pages-1)]
            "1-3,5,7-12" -> [(0, 2), (4, 4), (6, 11)]
        """
        if not ranges_text or not ranges_text.strip():
            raise ValueError("Page range string cannot be empty.")

        if max_pages < 1:
            raise ValueError("max_pages must be at least 1.")

        ranges: List[Tuple[int, int]] = []
        parts = [part.strip() for part in ranges_text.split(",") if part.strip()]

        for part in parts:
            if "-" in part:
                # Range format: "start-end" or "start-"
                range_parts = part.split("-", 1)
                start_str = range_parts[0].strip()
                end_str = range_parts[1].strip() if len(range_parts) > 1 else ""

                if not start_str:
                    raise ValueError(f"Invalid range format: '{part}' (missing start page)")

                try:
                    start = int(start_str)
                except ValueError:
                    raise ValueError(f"Invalid start page number: '{start_str}'")

                if end_str:
                    # Closed range: "start-end"
                    try:
                        end = int(end_str)
                    except ValueError:
                        raise ValueError(f"Invalid end page number: '{end_str}'")
                else:
                    # Open-ended range: "start-"
                    end = max_pages

            else:
                # Single page format: "page"
                try:
                    page = int(part)
                    start = page
                    end = page
                except ValueError:
                    raise ValueError(f"Invalid page number: '{part}'")

            # Validate bounds (1-based to max_pages)
            if start < 1 or start > max_pages:
                raise ValueError(
                    f"Start page {start} is out of bounds (1 to {max_pages})"
                )
            if end < 1 or end > max_pages:
                raise ValueError(
                    f"End page {end} is out of bounds (1 to {max_pages})"
                )
            if start > end:
                raise ValueError(
                    f"Start page {start} cannot be greater than end page {end}"
                )

            # Convert to 0-based indices
            ranges.append((start - 1, end - 1))

        return ranges

