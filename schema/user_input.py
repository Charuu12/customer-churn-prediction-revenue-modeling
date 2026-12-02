from pydantic import BaseModel, Field, model_validator


class UserInput(BaseModel):

    # ==========================================
    # ACCOUNT INFORMATION
    # ==========================================

    AccountAge: int = Field(
        ge=0,
        description="Customer account age in months. Automatically converted from years.",
        examples=[30]
    )

    MonthlyCharges: float = Field(
        ge=0,
        description="Monthly subscription charges. Use the same currency and scale as the training dataset.",
        examples=[15.5]
    )

    TotalCharges: float = Field(
        ge=0,
        description="Total charges accumulated throughout the customer's subscription.",
        examples=[372.0]
    )

    @model_validator(mode="before")
    @classmethod
    def convert_account_age(cls, data):

        if isinstance(data, dict) and "AccountAgeYears" in data:

            data = data.copy()

            years = data.pop("AccountAgeYears")

            data["AccountAge"] = round(float(years) * 12)

        return data

    # ==========================================
    # VIEWING BEHAVIOUR
    # ==========================================

    ViewingHoursPerWeek: float = Field(
        ge=0,
        description="Number of hours the customer spends watching content per week.",
        examples=[25.0]
    )

    AverageViewingDuration: float = Field(
        ge=0,
        description="Average duration of a customer's viewing session. Unit should match the training dataset.",
        examples=[3.5]
    )

    ContentDownloadsPerMonth: float = Field(
        ge=0,
        description="Number of content downloads made by the customer per month.",
        examples=[10.0]
    )

    UserRating: float = Field(
        ge=0,
        description="Rating provided by the customer. Use the rating scale defined in the dataset.",
        examples=[4.0]
    )

    WatchlistSize: float = Field(
        ge=0,
        description="Total number of titles saved in the customer's watchlist.",
        examples=[20.0]
    )

    # ==========================================
    # CUSTOMER SUPPORT
    # ==========================================

    SupportTicketsPerMonth: float = Field(
        ge=0,
        description="Number of customer support tickets raised per month.",
        examples=[2.0]
    )

    # ==========================================
    # SUBSCRIPTION DETAILS
    # ==========================================

    SubscriptionType: str = Field(
        description="Customer's subscription plan.",
        examples=["Premium"]
    )

    PaymentMethod: str = Field(
        description="Payment method used by the customer.",
        examples=["Credit Card"]
    )

    PaperlessBilling: str = Field(
        description="Indicates whether the customer uses paperless billing.",
        examples=["Yes"]
    )

    # ==========================================
    # CONTENT PREFERENCES
    # ==========================================

    ContentType: str = Field(
        description="Type of content preferred by the customer.",
        examples=["Both"]
    )

    MultiDeviceAccess: str = Field(
        description="Indicates whether the customer has multi-device access.",
        examples=["Yes"]
    )

    DeviceRegistered: str = Field(
        description="Device registered by the customer.",
        examples=["Mobile"]
    )

    GenrePreference: str = Field(
        description="Customer's preferred content genre.",
        examples=["Drama"]
    )

    Gender: str = Field(
        description="Customer gender category as represented in the dataset.",
        examples=["Female"]
    )

    ParentalControl: str = Field(
        description="Indicates whether parental controls are enabled.",
        examples=["Yes"]
    )

    SubtitlesEnabled: str = Field(
        description="Indicates whether subtitles are enabled.",
        examples=["Yes"]
    )