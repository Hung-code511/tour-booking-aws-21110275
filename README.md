# Tour Booking Platform with Destination Recommendations

Đề tài môn **Cloud Computing (Đợt 2 — HK1 2026–2027)** tại Trường Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE).

- **Sinh viên thực hiện:** Phạm Phúc Hưng — MSSV: `21110275`
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng
- **AWS Account ID:** `3298-4040-2283`
- **Region:** `us-east-1` (AWS Learner Lab)
- **Tags quản lý chi phí:** `Project=TourBooking`, `Owner=21110275`

## Kiến trúc hệ thống

```mermaid
flowchart TB
    User([Người dùng / Trình duyệt])
    subgraph AWS ["AWS Learner Lab (us-east-1 | Account: 3298-4040-2283)"]
        EB["Elastic Beanstalk<br/>(Web App: Backend / Frontend)"]
        S3["Amazon S3<br/>(tour-booking-photos-21110275)"]
        RDS[("Amazon RDS - MySQL<br/>(users, tours, bookings, reviews)")]
        Lambda["AWS Lambda<br/>(RecommendToursFunction - LabRole)"]
        DDB[("Amazon DynamoDB<br/>(TourMetadata)")]
        CW["Amazon CloudWatch<br/>(Logs & Monitoring - Tuần 3)"]
    end
    User -->|HTTP/HTTPS| EB
    User -->|Load ảnh tour| S3
    EB -->|Upload ảnh| S3
    EB -->|SQL Transaction - Chống overbooking| RDS
    EB -->|Gọi gợi ý tour| Lambda
    Lambda -->|Đọc region/tags| DDB
    EB -.-> CW
    Lambda -.-> CW
