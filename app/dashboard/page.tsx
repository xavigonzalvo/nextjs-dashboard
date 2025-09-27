"use client";

import { useAuth } from "../contexts/AuthContext";
import { Typography, Card, CardContent, Box } from "@mui/material";

export default function DashboardHome() {
  const { user } = useAuth();

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Welcome to Finance Buddy
      </Typography>

      <Card sx={{ mt: 2 }}>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            User Information
          </Typography>
          <Typography variant="body1">
            <strong>Name:</strong> {user?.name || "N/A"}
          </Typography>
          <Typography variant="body1">
            <strong>Email:</strong> {user?.email}
          </Typography>
          <Typography variant="body1">
            <strong>Member since:</strong>{" "}
            {user?.createdAt
              ? new Date(user.createdAt).toLocaleDateString()
              : "N/A"}
          </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}
