"use client";

import Button from "@mui/material/Button";
import Link from "next/link";

export default function Home() {
  return (
    <Button component={Link} href="/dashboard" variant="contained">
      Go to Dashboard
    </Button>
  );
}
